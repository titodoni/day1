# Bucket List Traveller — Build & Prep Plan

**Builder:** Tito Doni Asmoro (solo)  
**Priority #1:** Kiroween submission — **5 Dec 2026, 05:00 WIB**  
**Priority #2:** Santai Hackathon #1 submission — **8 Dec 2026, 11:59 PM ET (9 Dec, 11:59 AM WIB)**  
**Budget:** $100 Santai credits ($0 external paid APIs)

---

## 1. Architecture (Standalone App in Santai Codebase)

Santai Hub is the builder & hosting workspace (`Codebase` deployed to `*.artifacts.sant.ai`, synced with `titodoni/bucket-list-traveller`). The app itself runs **100% standalone** for end users with no login wall:

1. **Data Layer (Inside the App)**
   - **Pre-verified Seed Dataset:** Compiled from `santai/knowledge-base/seed-candidates-unverified.json` (after running `scripts/geocode_places.py` and verifying `closedDays` + sourced `Cost Band`s) plus city transport rules from `santai/knowledge-base/city-transport-rules.md`.
   - **Mutable Collaborative State:** App database/store holding canonical city `Bucket List`s, `community-geocoded` `Place`s, `Vote`s (1 per browser ID), and creator-editable `Fork`s.
   - **Personal State:** `Tick`ed `Place` IDs and `Fork` edit tokens stored in browser `localStorage`.
2. **Planner & Honesty Engine (Inside the App Backend/Logic)**
   - Implements the exact rules in `santai/agent-system-prompt.md` deterministically (Haversine distance from `Origin`, `maxKm` filtering, `closedDays` check, up to 2 `Activity Type`s, optional 1 `Pinned Place`, `Tick` exclusion toggle, `bestTime` slot placement, transport leg/clustering rules, Manhattan/London/Paris/Tokyo/Singapore car warnings, `Cut List` generation with plain-language reasons, and sourced-only `Cost Band` summation).
   - Running the core planner deterministically in app code guarantees instant response (<100ms), zero hallucinations, and $0 per-visitor inference cost; an optional LLM polish layer can summarize explanations if configured with Santai credits.
3. **Frontend UI (Web App)**
   - **City + `Origin` selector:** 5 seed cities + normalized canonical lookup creating an empty `Bucket List` via `City Template` for new cities, plus separate `Origin` (`City Center`, neighbourhood, or `Use my GPS`).
   - **`Bucket List` view:** Sorted by `Vote`s; supports `Vote`, personal `Tick`, `Add Place` (live OpenStreetMap Nominatim geocoding + ~100m duplicate check -> `community-geocoded`), and `Fork` (same-city copy with `Vote`s reset to 0).
   - **10-second `Itinerary` builder:** KM range (`5 | 10 | 25 | 50`), transport (`Walk | Public Transport | Motorbike | Car`), 1–2 `Activity Type`s, optional 1 `Pinned Place`, target day (`today | tomorrow | day-of-week`), and `Include visited` toggle.
   - **1-Day `Itinerary` & In-App `Morning Check`:** Morning / Afternoon / Evening stops, km hops, labeled rough visit-duration estimates, sourced spend range, per-stop `Open in Google Maps` link, prominent **"Skipped to keep today realistic" (`Cut List`)** card, `Morning Check` day-of audit banner (per `santai/workflow-morning-check.md`), and `Share this day` / `Share this list` links.
4. **Optional Santai Project Companions (On Santai Hub)**
   - Publish `santai/knowledge-base/` as a cloneable Santai `Knowledge base`, `santai/agent-system-prompt.md` as a companion `Agent`, and `santai/workflow-morning-check.md` as a Santai `Workflow` inside the same Santai Project if desired — without coupling the public web app's runtime to them.

---

## 2. Phase Schedule

### Phase 0 — Prep Before Kiroween & Santai Credits (1–4 Dec, short pockets)
- Verify 12–15 `Place`s per seed city using `scripts/geocode_places.py` (Nominatim) + manual check for `closedDays` and sourced `Cost Band`s.
- Keep docs and specs synced in `titodoni/bucket-list-traveller` so Santai Codebase can pull directly.
- **Zero app coding** until Kiroween is submitted on 5 Dec 05:00 WIB.

### Phase 1 — Santai Codebase Import & Seed Verification (5 Dec)
- Import `titodoni/bucket-list-traveller` into a Santai `Codebase`.
- Run `scripts/geocode_places.py` to generate verified coordinates (`seed-places.json`) and verify `closedDays` / sourced `Cost Band`s.
- Scaffold the standalone web app and implement the deterministic planner + `Cut List` engine with unit tests covering the 5 test cases in `santai/agent-system-prompt.md`.

### Phase 2 — Core App Loop (6 Dec)
- Build City + `Origin` picker, `Bucket List` (`Vote`, `Tick`, `Add Place` with Nominatim + ~100m duplicate check, `City Template`, `Fork`).
- Wire filter controls (KM, transport, `Activity Type`, 1 `Pinned Place`, target day) to the planner engine.
- Render 1-Day `Itinerary` + **Cut List** + `Open in Google Maps` stop links.

### Phase 3 — Morning Check, Share Card & Polish (7 Dec)
- Implement in-app `Morning Check` banner on saved `Itinerary` links.
- Polish `Share this day` card (screenshot-clean layout + `Fork this list` CTA) and `Share this list` link.
- Seed 1 demonstration community `City Template` (e.g., `Jakarta — Menteng`) via the live app UI and deploy to `*.artifacts.sant.ai`.

### Phase 4 — Demo Recording, Verification & Feedback Submission (8 Dec)
- Test the live `*.artifacts.sant.ai` URL across NYC (`Public Transport` vs `Walk` vs `Car`), `Fork`, Jakarta Menteng, and `Morning Check`.
- Record demo following `docs/DEMO-SCRIPT.md`, fill Feedback Prize placeholders in `docs/DEMO-SCRIPT.md`, and submit before 8 Dec 11:59 PM ET.

---

## 3. Must-Ship vs Cut-If-Tight Guardrail

| Must-Ship (Core Loop) | Cut First If Behind on 7 Dec |
|---|---|
| 5 seed cities + empty `City Template` normalization | Multi-stop combined Google Maps URL (keep per-stop link) |
| `Origin` + KM range + 4 transport modes + 2 `Activity Type`s | `Cost Band` UI badge filtering (keep text spend range) |
| `Add Place` with Nominatim + ~100m duplicate check | Companion Santai Workflow/Agent bases (app works standalone) |
| `Vote`, local `Tick`, `Fork`, 1 `Pinned Place` | Inline "Reroll single stop" button |
| `Itinerary` + **Cut List** + `Share this day` card | — (Never cut **Cut List**; it is the core proof) |
