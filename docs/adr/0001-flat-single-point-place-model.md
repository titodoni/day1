# Flat Single-Point Place Model

Every Place in a Bucket List represents a single named physical location with one pair of geographic coordinates and one or two Activity Types, rather than a multi-stop area, cluster, or walking route.

## Considered Options

- **Clusters and routes as stored entries:** Matches brainstorm descriptions like "Central Park and the Met area," but creates inconsistent data shapes when calculating Haversine distances, checking duplicates, or ticking off individual stops.
- **Flat single-point Places (chosen):** Keeps the Knowledge Base, geocoding check, duplicate detection, and personal Tick state uniform; neighborhood clustering is delegated to the itinerary-planning Agent at generation time.
