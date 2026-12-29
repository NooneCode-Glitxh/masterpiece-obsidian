---
type: guide
from: "MicrosoftDocs/playfab-docs"
source: "https://github.com/MicrosoftDocs/playfab-docs/blob/HEAD/playfab-docs/multiplayer/lobby/unity-multiplayer-api-reference/PlayFab.Multiplayer/PlayFabMultiplayer.PlayFabMultiplayerServer.OnServerLobbyCreateAndClaimCompletedHandler.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# PlayFabMultiplayer.PlayFabMultiplayerServer.OnServerLobbyCreateAndClaimCompletedHandler delegate

Handler for when the operation started by a previous call to [`CreateAndClaimServerLobby`](PlayFabMultiplayer.PlayFabMultiplayerServer/CreateAndClaimServerLobby.md) completed.

```csharp
public delegate void OnServerLobbyCreateAndClaimCompletedHandler(Lobby lobby, int result);
```

| parameter | description |
| --- | --- |
| lobby | The lobby that was created and claimed. |
| result | Indicates that the CreateAndClaimServerLobby operation Succeeded or provides the reason that it failed. |

## See Also

* class [Lobby](Lobby.md)
* class [PlayFabMultiplayerServer](PlayFabMultiplayer.PlayFabMultiplayerServer.md)
* namespace [PlayFab.Multiplayer](../PlayFabMultiplayerSDK.md)

