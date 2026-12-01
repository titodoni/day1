# Split Mutable User State from Santai Knowledge Base

Live collaborative state (`Bucket List` entries added by users, `Vote` counts, `Fork`s, and `community-geocoded` `Place`s) lives in the `Codebase` application store, personal `Tick`s live in browser localStorage, and curated seed `Place`s plus city transport reality rules live in Santai's `Knowledge Base`.

## Considered Options

- **Everything inside Santai Knowledge Base:** Keeps a single store, but makes concurrent public `Vote`s, per-user `Tick`s, and instant duplicate/geocoding checks clumsy or impossible without login.
- **Hybrid split (chosen):** Lets the `Codebase` handle fast unauthenticated writes (`Vote`, `Tick`, `Fork`, automated `Add Place`) while Santai's `Knowledge Base` grounds the `Agent` and `Workflow` with verified seed data and city-specific transport constraints.
