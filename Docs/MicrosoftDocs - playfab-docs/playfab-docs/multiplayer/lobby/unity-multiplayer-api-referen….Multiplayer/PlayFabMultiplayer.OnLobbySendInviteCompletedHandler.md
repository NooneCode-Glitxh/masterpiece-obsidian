---
type: guide
from: "MicrosoftDocs/playfab-docs"
source: "https://github.com/MicrosoftDocs/playfab-docs/blob/HEAD/playfab-docs/multiplayer/lobby/unity-multiplayer-api-reference/PlayFab.Multiplayer/PlayFabMultiplayer.OnLobbySendInviteCompletedHandler.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# PlayFabMultiplayer.OnLobbySendInviteCompletedHandler delegate

Handler for when the operation started by a previous call to [`SendInvite`](Lobby/SendInvite.md) completed.

```csharp
public delegate void OnLobbySendInviteCompletedHandler(Lobby lobby, PFEntityKey sender, 
    PFEntityKey invitee, int result);
```

| parameter | description |
| --- | --- |
| lobby | The lobby involved with the operation. |
| sender | The local user which attempted to send the invite. |
| invitee | The entity which was invited. |
| result | Indicates that the SendInvite operation Succeeded or provides the reason that it failed. |

## See Also

* class [Lobby](Lobby.md)
* class [PFEntityKey](./PFEntityKey.md)
* class [PlayFabMultiplayer](./PlayFabMultiplayer.md)
* namespace [PlayFab.Multiplayer](../PlayFabMultiplayerSDK.md)

