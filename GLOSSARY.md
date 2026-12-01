# Bucket List Traveller

A collaborative city-list and single-day itinerary planner built around realistic distance limits, transport modes, and honest constraints.

## Language

**Place**:
A single named physical location in a city with geographic coordinates and one or two Activity Types.
_Avoid_: Cluster, area, route, stop bundle

**Activity Type**:
A category tag describing the kind of experience a Place offers, used to filter which Places qualify for an Itinerary.
_Avoid_: Vibe, mood, theme

**Itinerary**:
A single full-day schedule divided into Morning, Afternoon, and Evening, containing ordered Places that fit within a distance limit and transport mode.
_Avoid_: Feed, multi-day trip, half-day plan

**Vote**:
A communal endorsement on a Place within a list indicating shared interest from contributors.
_Avoid_: Like, star, rating

**Tick**:
A personal completion marker recording that a specific traveller has visited a Place.
_Avoid_: Global done state, check-in

**Fork**:
A same-city copy of a list that keeps its Places while resetting Votes to zero for a personal variation.
_Avoid_: Clone (within the same city)

**City Template**:
A cross-city copy that carries only the list structure and Activity Types into a new empty city.
_Avoid_: Clone (across cities), scaffold

**Bucket List**:
The public, collaborative collection of verified Places for a city, ranked by Votes and open to community contributions.
_Avoid_: Day basket, shortlist, feed

**Origin**:
The starting point within a city (City Center, a chosen neighbourhood, or current GPS) that centers the distance limit circle for an Itinerary.
_Avoid_: Home base, default city pin

**Cost Band**:
A sourced price range attached to a Place with a recorded reference, used to compute an Itinerary's spend range.
_Avoid_: Estimated price, AI budget

**Verification Status**:
A marker distinguishing Places checked manually before launch from Places validated only by automated location lookup.
_Avoid_: Trust score, approval state

**Morning Check**:
A day-of re-evaluation of a saved Itinerary against current Bucket List updates and personal Ticks.
_Avoid_: Live tracker, push alert

**Pinned Place**:
A single Place marked as required by a traveller before generating an Itinerary, anchoring the plan around it within active filters.
_Avoid_: Anchor stop, locked item

**Cut List**:
The set of eligible Places excluded from an Itinerary due to distance, transport, closed-day, or pacing limits, paired with a plain-language reason for each cut.
_Avoid_: Rejected list, hidden drops
