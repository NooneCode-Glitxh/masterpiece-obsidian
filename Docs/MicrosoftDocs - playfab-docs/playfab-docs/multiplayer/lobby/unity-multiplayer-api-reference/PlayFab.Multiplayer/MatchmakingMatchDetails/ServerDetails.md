---
type: guide
from: "MicrosoftDocs/playfab-docs"
source: "https://github.com/MicrosoftDocs/playfab-docs/blob/HEAD/playfab-docs/multiplayer/lobby/unity-multiplayer-api-reference/PlayFab.Multiplayer/MatchmakingMatchDetails/ServerDetails.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# MatchmakingMatchDetails.ServerDetails property

The details of the server associated with this match.

```csharp
public MultiplayerServerDetails ServerDetails { get; }
```

## Remarks

This field will be populated if the matchmaking queue associated with the ticket has enabled PlayFab Multiplayer Server allocation.

## See Also

* class [MultiplayerServerDetails](../MultiplayerServerDetails.md)
* class [MatchmakingMatchDetails](../MatchmakingMatchDetails.md)
* namespace [PlayFab.Multiplayer](../../PlayFabMultiplayerSDK.md)

