# Bucket List Traveller

Built for **Santai Hackathon #1** by Tito Doni Asmoro.

Turns a public, collaborative city bucket list into **one honest, realistic day itinerary** that respects your distance limit, transport mode, and chosen activity focus — and cuts whatever doesn't fit with a plain-language reason.

## Repository Structure

- [`GLOSSARY.md`](GLOSSARY.md) — Canonical domain language (`Place`, `Bucket List`, `Origin`, `Itinerary`, `Vote`, `Tick`, `Fork`, `City Template`, `Cost Band`, `Pinned Place`, `Cut List`, `Morning Check`, `Verification Status`).
- [`docs/adr/`](docs/adr/) — Architecture Decision Records (`0001` flat single-point `Place` model, `0002` strict sourced-only data, `0003` standalone Codebase web app with no runtime dependency on Santai Hub).
- [`docs/BUILD-PLAN.md`](docs/BUILD-PLAN.md) — Phased implementation plan and MVP cut-line for the Dec 5–8 Santai sprint.
- [`docs/DEMO-SCRIPT.md`](docs/DEMO-SCRIPT.md) — 2-beat demo flow and Santai Feedback Prize draft.
- [`santai/agent-system-prompt.md`](santai/agent-system-prompt.md) — Trip Planner rules, JSON output contract, and 5 adversarial test cases (for the in-app engine or optional companion Agent).
- [`santai/workflow-morning-check.md`](santai/workflow-morning-check.md) — `Morning Check` audit spec (for the in-app banner or optional companion Workflow).
- [`santai/knowledge-base/`](santai/knowledge-base/) — City transport reality rules, `Place` JSON schema, and 60 unverified seed candidate drafts across New York, London, Paris, Tokyo, and Singapore.
- [`scripts/geocode_places.py`](scripts/geocode_places.py) — OpenStreetMap Nominatim geocoder and offline domain/duplicate validator.

## Seed Validation

```bash
python3 scripts/geocode_places.py --self-test
python3 scripts/geocode_places.py --input santai/knowledge-base/seed-candidates-unverified.json --check-only
```
