---
type: guide
from: "MicrosoftDocs/playfab-docs"
source: "https://github.com/MicrosoftDocs/playfab-docs/blob/HEAD/playfab-docs/multiplayer/lobby/unity-multiplayer-api-reference/PlayFab.Multiplayer/LobbyServerConnectionStatus.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# LobbyServerConnectionStatus enumeration

Values representing the current status of the Lobby Server's connection status to the notification service.

```csharp
public enum LobbyServerConnectionStatus : uint
```

## Values

| name | value | description |
| --- | --- | --- |
| NotConnected | `0` | The Lobby Server isn't connected to the notification service. |
| Connected | `1` | The Lobby Server is connected to the notification service. |

## See Also

* namespace [PlayFab.Multiplayer](../PlayFabMultiplayerSDK.md)

