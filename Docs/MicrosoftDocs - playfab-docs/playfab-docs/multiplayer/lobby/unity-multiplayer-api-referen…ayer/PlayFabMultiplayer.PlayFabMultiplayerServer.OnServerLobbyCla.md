---
type: guide
from: "MicrosoftDocs/playfab-docs"
source: "https://github.com/MicrosoftDocs/playfab-docs/blob/HEAD/playfab-docs/multiplayer/lobby/unity-multiplayer-api-reference/PlayFab.Multiplayer/PlayFabMultiplayer.PlayFabMultiplayerServer.OnServerLobbyClaimCompletedHandler.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# PlayFabMultiplayer.PlayFabMultiplayerServer.OnServerLobbyClaimCompletedHandler delegate

Handler for when the operation started by a previous call to [`ClaimServerLobby`](PlayFabMultiplayer.PlayFabMultiplayerServer/ClaimServerLobby.md) completed.

```csharp
public delegate void OnServerLobbyClaimCompletedHandler(Lobby lobby, string lobbyId, int result);
```

| parameter | description |
| --- | --- |
| lobby | The lobby that was claimed. |
| lobbyId | The ID of the Lobby to claim. |
| result | Indicates that the ClaimServerLobby operation Succeeded or provides the reason that it failed. |

## See Also

* class [Lobby](Lobby.md)
* class [PlayFabMultiplayerServer](PlayFabMultiplayer.PlayFabMultiplayerServer.md)
* namespace [PlayFab.Multiplayer](../PlayFabMultiplayerSDK.md)

