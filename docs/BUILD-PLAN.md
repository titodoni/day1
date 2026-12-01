# Bucket List Traveller — Build & Prep Plan

**Builder:** Tito Doni Asmoro (solo)  
**Priority #1:** Kiroween submission — **5 Dec 2026, 05:00 WIB**  
**Priority #2:** Santai Hackathon #1 submission — **8 Dec 2026, 11:59 PM ET (9 Dec, 11:59 AM WIB)**  
**Budget:** $100 Santai credits ($0 external paid APIs)

---

## 1. Architecture Across Santai's Four Components

1. **Knowledge Base (`santai/knowledge-base/`)**
   - Holds curated `seed-verified` `Place` records for the 5 seed cities (`New York`, `London`, `Paris`, `Tokyo`, `Singapore`) and `city-transport-rules.md`.
   - Every seed `Place` has verified coordinates (`lat`, `lng`), 1–2 `Activity Type` tags, optional `bestTime`, optional `closedDays`, and optional sourced `Cost Band` (`costBand` + `costSource`).
2. **Codebase (Web App)**
   - **City + `Origin` selector:** Pick one of the 5 seed cities or enter/create a canonical city via `City Template`. Separate `Origin` selector (`City Center`, neighbourhood/address, or `Use my GPS`).
   - **`Bucket List` view:** Sorted by `Vote`s; supports `Vote` (1 per browser ID), personal `Tick` (browser `localStorage`), `Add Place` (live automated Nominatim geocoding + ~100m duplicate check -> `community-geocoded`), and `Fork` (same-city copy with `Vote`s reset to 0, creator-editable via token).
   - **10-second `Itinerary` builder:** KM range (`5 | 10 | 25 | 50`), transport (`Walk | Public Transport | Motorbike | Car`), 1–2 `Activity Type`s, optional 1 `Pinned Place`, optional `"Include visited (Ticked) places"` toggle, optional target day (`today | tomorrow | day-of-week`) for `closedDays` check.
   - **1-Day `Itinerary` output:** Morning / Afternoon / Evening stops, km from previous stop, labeled rough visit-duration estimates, sourced spend range (explicitly noting unpriced stops), 1-tap `Open in Google Maps` per stop, prominent **Cut List** box ("Skipped to keep today realistic"), and 2 share links (`Share this day` read-only card + `Share this list`).
3. **Agent (`santai/agent-system-prompt.md`)**
   - Reads filtered candidate `Place`s + `city-transport-rules.md` + user constraints (`Origin`, KM, transport, `Activity Type`, `Pinned Place`, target day).
   - Enforces strict filter honesty, transport leg limits/clustering, `closedDays` exclusion, and `Cut List` explanations. Never invents hours, routes, travel minutes, or prices.
4. **Workflow (`santai/workflow-morning-check.md`)**
   - Runs `Morning Check` on a saved `Itinerary` against current `Bucket List` state, `closedDays` for today, and browser `Tick`s; surfaces a `Morning Check` banner highlighting Stop 1 and any suggested swap.

---

## 2. Phase Schedule

### Phase 0 — Prep Before Kiroween & Santai Credits (1–4 Dec, short pockets)
- Verify 12–15 `Place`s per seed city using `scripts/geocode_places.py` (Nominatim) + manual check for `closedDays` and sourced `Cost Band`s.
- Keep `santai/` specs and `seed-places.json` ready so Day 1 on Santai Hub is pure assembly.
- **Zero app coding** until Kiroween is submitted on 5 Dec 05:00 WIB.

### Phase 1 — Santai Hub Bootstrap & KB/Agent Validation (5 Dec)
- Redeem $100 Santai credit; create project on Santai Hub.
- Upload `city-transport-rules.md` + verified seed dataset to Santai Knowledge Base.
- Load `santai/agent-system-prompt.md` into Santai Agent and run all 5 adversarial test cases from `santai/agent-system-prompt.md`.

### Phase 2 — Core Codebase Loop (6 Dec)
- Build City + `Origin` picker, `Bucket List` (`Vote`, `Tick`, `Add Place` with Nominatim + ~100m duplicate check, `City Template`, `Fork`).
- Wire filter controls (KM, transport, `Activity Type`, 1 `Pinned Place`, target day) to Santai Agent endpoint.
- Render 1-Day `Itinerary` + **Cut List** + `Open in Google Maps` stop links.

### Phase 3 — Workflow, Share Card & Polish (7 Dec)
- Implement `Morning Check` Santai Workflow and surface its banner on saved `Itinerary` links.
- Polish `Share this day` card (screenshot-clean layout + `Fork this list` CTA) and `Share this list` link.
- Seed 1 demonstration community `City Template` (e.g., `Jakarta — Menteng`) by running the real UI flow end-to-end as proof of cross-city travel.

### Phase 4 — Demo Recording, Verification & Feedback Submission (8 Dec)
- Run end-to-end acceptance checks on NYC (`Public Transport` vs `Walk` vs `Car`), `Fork`, and `Morning Check`.
- Record 10-second / 60-second demo following `docs/DEMO-SCRIPT.md`.
- Complete real Santai Feedback entry (fill placeholders in `docs/DEMO-SCRIPT.md`) and submit well before 8 Dec 11:59 PM ET.

---

## 3. Must-Ship vs Cut-If-Tight Guardrail

| Must-Ship (Core Loop) | Cut First If Behind on 7 Dec |
|---|---|
| 5 seed cities + empty `City Template` normalization | Multi-stop combined Google Maps URL (keep per-stop link) |
| `Origin` + KM range + 4 transport modes + 2 `Activity Type`s | `Cost Band` UI badge filtering (keep text spend range) |
| `Add Place` with Nominatim + ~100m duplicate check | Automated daily cron trigger (keep on-open `Morning Check` Workflow trigger) |
| `Vote`, local `Tick`, `Fork`, 1 `Pinned Place` | Inline "Reroll single stop" button |
| `Itinerary` + **Cut List** + `Share this day` card | — (Never cut **Cut List**; it is the core proof) |
