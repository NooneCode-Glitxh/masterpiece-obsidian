---
type: guide
from: "MicrosoftDocs/playfab-docs"
source: "https://github.com/MicrosoftDocs/playfab-docs/blob/HEAD/playfab-docs/multiplayer/lobby/unity-multiplayer-api-reference/PlayFab.Multiplayer/LobbyInviteListenerStatus.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# LobbyInviteListenerStatus

Values representing the current status of an invite listener.

```csharp
public enum LobbyInviteListenerStatus : uint
```

## Values

| name | value | description |
| --- | --- | --- |
| NotListening | `0` | The invite listener has not been started or has been stopped and is not listening for invites. |
| Listening | `1` | The invite listener has been established and is listening for invites. |
| NotAuthorized | `2` | The listening entity was not authorized to establish an invite listener. |

## See Also

* namespace [PlayFab.Multiplayer](../PlayFabMultiplayerSDK.md)

