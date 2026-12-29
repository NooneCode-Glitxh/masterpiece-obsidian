---
type: guide
from: "MicrosoftDocs/playfab-docs"
source: "https://github.com/MicrosoftDocs/playfab-docs/blob/HEAD/playfab-docs/multiplayer/lobby/unity-multiplayer-api-reference/PlayFab.Multiplayer/PlayFabMultiplayer.OnLobbyLeaveCompletedHandler.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# PlayFabMultiplayer.OnLobbyLeaveCompletedHandler delegate

Handler for when the operation started by a previous call to [`Leave`](Lobby/Leave.md) completed.

```csharp
public delegate void OnLobbyLeaveCompletedHandler(Lobby lobby, PFEntityKey localUser);
```

| parameter | description |
| --- | --- |
| lobby | The lobby involved with the operation. |
| localUser | The local user provided to the call associated with this state change. May be null. If this value is null it signifies that the title requested all local members leave the specified lobby. |

## See Also

* class [Lobby](Lobby.md)
* class [PFEntityKey](./PFEntityKey.md)
* class [PlayFabMultiplayer](./PlayFabMultiplayer.md)
* namespace [PlayFab.Multiplayer](../PlayFabMultiplayerSDK.md)

