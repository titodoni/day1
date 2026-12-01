# Strict Sourced-Only Data and Honest Estimates

Unseeded cities start empty from a City Template rather than using AI-generated place lists, and Itineraries never display AI-guessed prices or fabricated minute-by-minute travel times.

## Considered Options

- **AI-curated cold-start lists with estimated budgets and travel minutes:** Produces fuller screens immediately for cities like Jakarta, but risks hallucinated or closed venues, fake local prices, and misleading straight-line traffic times.
- **Sourced-only data with explicit gaps (chosen):** Preserves trust by computing spend ranges strictly from Places that carry a sourced Cost Band (explicitly noting excluded stops), showing exact straight-line km with qualitative transport warnings, and labeling visit durations as rough category estimates.
