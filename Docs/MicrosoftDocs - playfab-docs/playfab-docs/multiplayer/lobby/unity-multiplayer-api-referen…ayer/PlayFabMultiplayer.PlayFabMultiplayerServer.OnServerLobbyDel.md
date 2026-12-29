---
type: guide
from: "MicrosoftDocs/playfab-docs"
source: "https://github.com/MicrosoftDocs/playfab-docs/blob/HEAD/playfab-docs/multiplayer/lobby/unity-multiplayer-api-reference/PlayFab.Multiplayer/PlayFabMultiplayer.PlayFabMultiplayerServer.OnServerLobbyDeleteCompletedHandler.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# PlayFabMultiplayer.PlayFabMultiplayerServer.OnServerLobbyDeleteCompletedHandler delegate

Handler for when the operation started by a previous call to [`ServerDeleteLobby`](Lobby/ServerDeleteLobby.md) completed.

```csharp
public delegate void OnServerLobbyDeleteCompletedHandler(Lobby lobby);
```

| parameter | description |
| --- | --- |
| lobby | The lobby involved with the operation. |

## See Also

* class [Lobby](Lobby.md)
* class [PlayFabMultiplayerServer](PlayFabMultiplayer.PlayFabMultiplayerServer.md)
* namespace [PlayFab.Multiplayer](../PlayFabMultiplayerSDK.md)

