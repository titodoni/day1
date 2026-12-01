# Standalone Web App in Codebase (No Runtime Dependency on Santai Hub)

Bucket List Traveller runs as a self-contained web application inside the Santai `Codebase` (`*.artifacts.sant.ai`): its UI, data persistence (`Bucket List`s, `Place`s, `Vote`s, `Fork`s, personal `Tick`s), itinerary/Cut-List engine, and in-app `Morning Check` execute inside the app itself rather than calling Santai Hub `Agent` or `Workflow` APIs at visitor request time.

## Considered Options

- **Runtime coupling to Santai Agent and Workflow:** Requires visitor requests to route through Santai Hub's private/signed-in MCP tools and introduces latency and auth barriers for public users opening a shared itinerary link.
- **Self-contained Codebase app with optional Santai Project companions (chosen):** Keeps the published `Codebase` fast, deterministic, and usable by any anonymous visitor or hackathon judge with zero login wall, while `santai/` specs can also populate companion Knowledge Base, Agent, and Workflow bases in the Santai Project.
