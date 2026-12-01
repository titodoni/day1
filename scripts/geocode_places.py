#!/usr/bin/env python3
"""Geocode seed Place drafts via OpenStreetMap Nominatim and validate domain rules."""

from __future__ import annotations

import argparse
import json
import math
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path
from typing import Any

VALID_ACTIVITY_TYPES = {
    "food",
    "nature",
    "culture",
    "family",
    "shopping",
    "nightlife",
    "adventure",
}
VALID_BEST_TIMES = {"morning", "afternoon", "evening", "any"}
VALID_DAYS = {
    "monday",
    "tuesday",
    "wednesday",
    "thursday",
    "friday",
    "saturday",
    "sunday",
}
VALID_STATUSES = {"unverified-draft", "seed-verified", "community-geocoded"}
DUPLICATE_RADIUS_KM = 0.1  # 100 meters


def haversine_km(lat1: float, lng1: float, lat2: float, lng2: float) -> float:
    """Return great-circle distance in kilometers between two coordinates."""
    r = 6371.0
    phi1, phi2 = math.radians(lat1), math.radians(lat2)
    dphi = math.radians(lat2 - lat1)
    dlambda = math.radians(lng2 - lng1)
    a = (
        math.sin(dphi / 2) ** 2
        + math.cos(phi1) * math.cos(phi2) * math.sin(dlambda / 2) ** 2
    )
    return 2 * r * math.atan2(math.sqrt(a), math.sqrt(1 - a))


def validate_places(places: list[dict[str, Any]]) -> list[str]:
    """Validate place records against Bucket List Traveller domain constraints."""
    errors: list[str] = []
    seen_ids: set[str] = set()

    for idx, place in enumerate(places):
        pid = place.get("id", f"<index {idx}>")
        if pid in seen_ids:
            errors.append(f"{pid}: duplicate id")
        seen_ids.add(pid)

        activities = place.get("activityTypes", [])
        if not (1 <= len(activities) <= 2) or not set(activities).issubset(
            VALID_ACTIVITY_TYPES
        ):
            errors.append(f"{pid}: activityTypes must have 1-2 valid entries")

        if place.get("bestTime") not in VALID_BEST_TIMES:
            errors.append(f"{pid}: invalid bestTime")

        closed = place.get("closedDays", [])
        if not set(closed).issubset(VALID_DAYS):
            errors.append(f"{pid}: invalid closedDays")

        status = place.get("verificationStatus")
        if status not in VALID_STATUSES:
            errors.append(f"{pid}: invalid verificationStatus")

        lat, lng = place.get("lat"), place.get("lng")
        if status != "unverified-draft" and (lat is None or lng is None):
            errors.append(f"{pid}: verified/geocoded place missing lat/lng")

        if place.get("costBand") and not place.get("costSource"):
            errors.append(f"{pid}: costBand requires non-empty costSource")

    # Proximity duplicate check for geocoded places
    geocoded = [
        p for p in places if p.get("lat") is not None and p.get("lng") is not None
    ]
    for i, a in enumerate(geocoded):
        for b in geocoded[i + 1 :]:
            if a.get("city") != b.get("city"):
                continue
            dist = haversine_km(a["lat"], a["lng"], b["lat"], b["lng"])
            if dist <= DUPLICATE_RADIUS_KM:
                errors.append(
                    f"{a['id']} & {b['id']}: within {dist * 1000:.0f}m (potential duplicate)"
                )

    return errors


def geocode_nominatim(query: str, user_agent: str) -> tuple[float, float] | None:
    """Query OpenStreetMap Nominatim for a single place's coordinates."""
    params = urllib.parse.urlencode({"q": query, "format": "jsonv2", "limit": 1})
    url = f"https://nominatim.openstreetmap.org/search?{params}"
    req = urllib.request.Request(url, headers={"User-Agent": user_agent})
    with urllib.request.urlopen(req, timeout=15) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    if not data:
        return None
    return float(data[0]["lat"]), float(data[0]["lon"])


def run_self_tests() -> None:
    """Verify Haversine math and domain validation rules offline."""
    # ~1.0 km check: 0.009 deg latitude is ~1.0 km
    d = haversine_km(40.7580, -73.9855, 40.7670, -73.9855)
    assert 0.9 <= d <= 1.1, f"Unexpected distance: {d}"

    bad_cost = [
        {
            "id": "p1",
            "city": "New York",
            "name": "Spot",
            "area": "Midtown",
            "lat": 40.75,
            "lng": -73.98,
            "activityTypes": ["food"],
            "note": "ok",
            "bestTime": "any",
            "closedDays": [],
            "costBand": "$10-$20",
            "costSource": None,
            "verificationStatus": "seed-verified",
        }
    ]
    assert any("costSource" in e for e in validate_places(bad_cost))

    near_dupe = [
        {**bad_cost[0], "costSource": "official menu"},
        {
            **bad_cost[0],
            "id": "p2",
            "lat": 40.7501,
            "lng": -73.9801,
            "costSource": "official menu",
        },
    ]
    assert any("potential duplicate" in e for e in validate_places(near_dupe))
    print("Self-tests passed.")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, help="Input JSON file of Place drafts")
    parser.add_argument("--output", type=Path, help="Output JSON path when geocoding")
    parser.add_argument(
        "--check-only",
        action="store_true",
        help="Validate JSON without calling Nominatim",
    )
    parser.add_argument(
        "--self-test",
        action="store_true",
        help="Run offline unit tests",
    )
    parser.add_argument(
        "--user-agent",
        default="BucketListTravellerSeedTool/1.0 (hackathon prep)",
        help="User-Agent header for Nominatim usage policy",
    )
    args = parser.parse_args()

    if args.self_test:
        run_self_tests()
        return 0

    if not args.input:
        parser.error("--input is required unless --self-test is set")

    places = json.loads(args.input.read_text(encoding="utf-8"))

    if not args.check_only:
        for place in places:
            if place.get("lat") is not None and place.get("lng") is not None:
                continue
            query = place.get("queryHint") or f"{place['name']}, {place['city']}"
            coords = geocode_nominatim(query, args.user_agent)
            if coords:
                place["lat"], place["lng"] = round(coords[0], 6), round(coords[1], 6)
                place["verificationStatus"] = "community-geocoded"
                print(f"OK   {place['id']}: {place['lat']}, {place['lng']}")
            else:
                print(f"MISS {place['id']}: {query}", file=sys.stderr)
            time.sleep(1.1)  # Nominatim 1 req/s rate limit

        out_path = args.output or args.input
        out_path.write_text(json.dumps(places, indent=2) + "\n", encoding="utf-8")

    errors = validate_places(places)
    if errors:
        for err in errors:
            print(f"ERROR: {err}", file=sys.stderr)
        return 1

    print(f"Validated {len(places)} place(s) with 0 errors.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
