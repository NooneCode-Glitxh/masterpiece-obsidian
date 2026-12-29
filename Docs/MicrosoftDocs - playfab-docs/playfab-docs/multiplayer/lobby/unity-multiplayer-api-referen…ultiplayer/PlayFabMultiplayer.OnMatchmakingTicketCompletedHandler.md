---
type: guide
from: "MicrosoftDocs/playfab-docs"
source: "https://github.com/MicrosoftDocs/playfab-docs/blob/HEAD/playfab-docs/multiplayer/lobby/unity-multiplayer-api-reference/PlayFab.Multiplayer/PlayFabMultiplayer.OnMatchmakingTicketCompletedHandler.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# PlayFabMultiplayer.OnMatchmakingTicketCompletedHandler delegate

Handler for when a matchmaking ticket status has changed.

```csharp
public delegate void OnMatchmakingTicketCompletedHandler(MatchmakingTicket ticket, int result);
```

| parameter | description |
| --- | --- |
| ticket | The matchmaking ticket whose status changed. |
| result | Indicates whether the ticket found a match or provides the high-level reason that it failed. |

## See Also

* class [MatchmakingTicket](MatchmakingTicket.md)
* class [PlayFabMultiplayer](./PlayFabMultiplayer.md)
* namespace [PlayFab.Multiplayer](../PlayFabMultiplayerSDK.md)

