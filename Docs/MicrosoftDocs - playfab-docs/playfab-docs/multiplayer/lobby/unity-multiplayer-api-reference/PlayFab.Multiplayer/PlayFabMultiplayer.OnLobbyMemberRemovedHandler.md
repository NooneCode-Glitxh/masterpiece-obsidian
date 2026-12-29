---
type: guide
from: "MicrosoftDocs/playfab-docs"
source: "https://github.com/MicrosoftDocs/playfab-docs/blob/HEAD/playfab-docs/multiplayer/lobby/unity-multiplayer-api-reference/PlayFab.Multiplayer/PlayFabMultiplayer.OnLobbyMemberRemovedHandler.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# PlayFabMultiplayer.OnLobbyMemberRemovedHandler delegate

Handler for when a PlayFab entity was removed from a lobby as a member.

```csharp
public delegate void OnLobbyMemberRemovedHandler(Lobby lobby, PFEntityKey member, 
    LobbyMemberRemovedReason reason);
```

| parameter | description |
| --- | --- |
| lobby | The lobby involved with the operation. |
| member | The member entity which has been removed from the lobby. |
| reason | The reason `member` was removed from the lobby. |

## See Also

* class [Lobby](Lobby.md)
* class [PFEntityKey](./PFEntityKey.md)
* enum [LobbyMemberRemovedReason](LobbyMemberRemovedReason.md)
* class [PlayFabMultiplayer](./PlayFabMultiplayer.md)
* namespace [PlayFab.Multiplayer](../PlayFabMultiplayerSDK.md)

