# City Transport Reality Rules (Santai Knowledge Base)

Reference document read by the Trip Planner `Agent` to apply honest city-specific transport behavior. Never invent specific transit line schedules, ticket prices, or live traffic minutes beyond what is explicitly stated here or on a verified `Place`.

---

## Global Transport Mode Defaults
- **walk:** Max ~2.0 km per leg, max ~8.0 km total walking per day. Cluster stops inside a single neighborhood.
- **public_transport:** Allows multi-neighborhood days within `maxKm`, grouped by adjacent districts (Morning cluster -> Afternoon cluster -> Evening cluster) to avoid crisscrossing.
- **motorbike:** Flexible point-to-point hops across `maxKm` without car parking penalties; keep order geographically sequential.
- **car:** Check city-specific warnings below. Only recommend car when stops are spread out outside dense transit cores.

---

## Seed Cities

### New York
- **Preferred modes:** `public_transport` (Subway) and `walk` within one neighborhood cluster (Midtown, Lower Manhattan, Chelsea/High Line, Brooklyn waterfront).
- **Car warning:** Always warn when `car` is selected inside Manhattan (`Origin` in Midtown, Lower Manhattan, SoHo, Chelsea, Upper East/West Side, Harlem): heavy congestion, bridge/tunnel delays, and expensive parking make a car slower and less practical than Subway + walking.
- **Clustering note:** Avoid mixing Upper Manhattan/Harlem, Midtown, and DUMBO on a `walk` plan or tight `5 km` day unless ordered linearly.

### London
- **Preferred modes:** `public_transport` (Underground / bus) and `walk` along South Bank, Westminster, Bloomsbury, or Borough/Tower river clusters.
- **Car warning:** Always warn when `car` is selected in central London: Congestion Charge, restricted streets, and scarce parking make driving slower than Tube + walking for visitor itineraries.
- **Clustering note:** Group by river bank / central cluster; avoid zigzagging between East (Greenwich/Tower) and West (South Kensington/Westminster) twice in one day.

### Paris
- **Preferred modes:** `walk` (especially along the Seine and inside one arrondissement cluster) and `public_transport` (Metro).
- **Car warning:** Always warn when `car` is selected in central Paris: heavy central traffic, restricted zones, and tight parking work against a relaxed day.
- **Restraint note:** Treat major museums (e.g., Louvre and Musée d'Orsay) as alternatives rather than stacking both in one day unless one is explicitly the `Pinned Place`.

### Tokyo
- **Preferred modes:** `public_transport` (JR/Metro) and `walk` inside a single district (Asakusa, Shibuya/Harajuku, Shinjuku, Akihabara, Ueno).
- **Car warning:** Warn when `car` is selected in central Tokyo: rail transit is faster and parking is costly/unnecessary for visitor days.
- **Accuracy rule:** Order stops by district adjacency; never invent train line names, platform numbers, or transfer instructions not present in verified `Place` notes.
- **Restraint note:** Treat Tsukiji Outer Market and Toyosu as alternatives unless user explicitly overrides.

### Singapore
- **Preferred modes:** `public_transport` (MRT) and `walk` for compact waterfront/heritage clusters.
- **Climate pacing note:** Heat and humidity make long midday outdoor walks tiring — alternate outdoor stops (gardens, heritage streets) with shaded/indoor stops (hawker centers, museums, malls) during Afternoon where possible.
- **Car warning:** Note that `car` is usually unnecessary and costly in central Singapore compared to MRT + short walks.

---

## Unseeded / Community-Cloned Cities (Default Fallback)
- Apply global mode rules strictly using straight-line `distanceKm` and cluster proximity.
- In Southeast Asian metro areas (e.g., Jakarta) when `car` is chosen in dense central districts (such as Menteng / Thamrin / Sudirman), warn about peak-hour road congestion and note that `motorbike` or `public_transport` + short walks often beat cars on short hops.
