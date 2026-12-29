---
type: guide
from: "MicrosoftDocs/playfab-docs"
source: "https://github.com/MicrosoftDocs/playfab-docs/blob/HEAD/playfab-docs/multiplayer/lobby/unity-multiplayer-api-reference/PlayFab.Multiplayer/PlayFabMultiplayer.OnLobbyInviteListenerStatusChangedHandler.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# PlayFabMultiplayer.OnLobbyInviteListenerStatusChangedHandler delegate

Handler for when an invite listener's status has changed.

```csharp
public delegate void OnLobbyInviteListenerStatusChangedHandler(PFEntityKey listeningEntity, 
    LobbyInviteListenerStatus newStatus);
```

| parameter | description |
| --- | --- |
| listeningEntity | The entity associated with the invite listener. |
| newStatus | Value representing the current status of an invite listener. |

## See Also

* class [PFEntityKey](./PFEntityKey.md)
* enum [LobbyInviteListenerStatus](LobbyInviteListenerStatus.md)
* class [PlayFabMultiplayer](./PlayFabMultiplayer.md)
* namespace [PlayFab.Multiplayer](../PlayFabMultiplayerSDK.md)

