---
type: guide
from: "MicrosoftDocs/playfab-docs"
source: "https://github.com/MicrosoftDocs/playfab-docs/blob/HEAD/playfab-docs/player-progression/game-saves/limits.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# Limits for Game Saves

There are two limits to be aware of when using Game Saves:

- Title players are limited to 256MB of storage per title.
- Title players are limited to 100 service endpoint requests in any 2-minute period. This roughly maps to uploading via the client API 10 times per minute so you should not hit this limit.
