# Morning Check — Santai Workflow Spec

## Purpose
Run a fast, honest day-of re-check on a saved `Itinerary` without requiring paid live weather/traffic/booking APIs.

## Trigger
- **Primary (v1):** Invoked when a user opens a saved `Itinerary` link on the planned day (or taps **"Run Morning Check"** on the `Itinerary` page).
- **Optional (if Santai Workflow supports cron cleanly):** Morning run on the saved `targetDate` updating the stored `morningCheck` snapshot for that `Itinerary`.

## Inputs
- `savedItinerary` (ordered stop IDs, `city`, `origin`, `maxKm`, `transport`, `activityTypes`, `targetDate`)
- `currentBucketList` (live `Place` records from Codebase store — `Vote`s, `closedDays`, `verificationStatus`)
- `userTicks` (list of `placeId`s already `Tick`ed in browser `localStorage`)

## Workflow Steps (Deterministic First, Agent Second)
1. **Determine `todayDayOfWeek`** in the city's local timezone (or `targetDate`'s day).
2. **Audit each scheduled stop in `savedItinerary`:**
   - Is `stop.placeId` in `userTicks`? -> Flag `"already_ticked"` (suggest skipping or swapping).
   - Is `todayDayOfWeek` in `stop.closedDays`? -> Flag `"closed_today"` (must swap/cut).
   - Was the stop flagged unavailable/unverified in `currentBucketList`? -> Flag `"flagged_unavailable"`.
3. **Check for a stronger replacement (only if a stop was flagged OR a `Vote` surge occurred):**
   - Filter `currentBucketList` by the saved `Origin`, `maxKm`, `activityTypes`, `~closedDays`, and `~userTicks`.
   - If a stop was flagged, select the highest-`Vote` valid replacement closest to the affected slot's cluster.
4. **Identify Stop 1:**
   - First non-flagged stop remaining in Morning (or Afternoon if Morning is empty), with its `area` and `Open in Google Maps` link.

## Output Rendered as Top Banner on `Itinerary` Page
```json
{
  "checkedAt": "ISO-8601 timestamp",
  "status": "all_clear | changes_suggested",
  "firstStop": {
    "placeId": "string",
    "name": "string",
    "area": "string"
  },
  "alerts": [
    {
      "placeId": "string",
      "name": "string",
      "issue": "already_ticked | closed_today | flagged_unavailable",
      "suggestedSwap": {
        "placeId": "string",
        "name": "string",
        "reason": "string"
      }
    }
  ]
}
```
