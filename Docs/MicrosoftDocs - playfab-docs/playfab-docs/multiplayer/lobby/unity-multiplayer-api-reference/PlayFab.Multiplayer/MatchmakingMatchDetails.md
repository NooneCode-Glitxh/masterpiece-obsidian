---
type: guide
from: "MicrosoftDocs/playfab-docs"
source: "https://github.com/MicrosoftDocs/playfab-docs/blob/HEAD/playfab-docs/multiplayer/lobby/unity-multiplayer-api-reference/PlayFab.Multiplayer/MatchmakingMatchDetails.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# MatchmakingMatchDetails class

The resulting match information found by a completed ticket.

```csharp
public class MatchmakingMatchDetails
```

## Public Members

| name | description |
| --- | --- |
| [LobbyArrangementString](MatchmakingMatchDetails/LobbyArrangementString.md) { get; } | The lobby arrangement string associated with the match. |
| [MatchId](MatchmakingMatchDetails/MatchId.md) { get; } | The ID of the match. |
| [Members](MatchmakingMatchDetails/Members.md) { get; } | The members that have been matched together. |
| [RegionPreferences](MatchmakingMatchDetails/RegionPreferences.md) { get; } | Preferred regions for the match, sorted from most to least preferred. |
| [ServerDetails](MatchmakingMatchDetails/ServerDetails.md) { get; } | The details of the server associated with this match. |

## See Also

* namespace [PlayFab.Multiplayer](../PlayFabMultiplayerSDK.md)
