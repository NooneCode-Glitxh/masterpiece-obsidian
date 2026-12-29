---
type: guide
from: "MicrosoftDocs/playfab-docs"
source: "https://github.com/MicrosoftDocs/playfab-docs/blob/HEAD/playfab-docs/multiplayer/lobby/unity-multiplayer-api-reference/PlayFab.Multiplayer/MatchmakingMatchDetails/LobbyArrangementString.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# MatchmakingMatchDetails.LobbyArrangementString property

The lobby arrangement string associated with the match.

```csharp
public string LobbyArrangementString { get; }
```

## Remarks

This connection string can optionally be used with [`JoinArrangedLobby`](../PlayFabMultiplayer/JoinArrangedLobby.md) to join a lobby associated with this match result. The lobby is not created until a user attempts to join it.

## See Also

* class [MatchmakingMatchDetails](../MatchmakingMatchDetails.md)
* namespace [PlayFab.Multiplayer](../../PlayFabMultiplayerSDK.md)

