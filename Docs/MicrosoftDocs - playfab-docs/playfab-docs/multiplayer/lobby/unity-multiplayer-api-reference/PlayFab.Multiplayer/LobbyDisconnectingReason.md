---
type: guide
from: "MicrosoftDocs/playfab-docs"
source: "https://github.com/MicrosoftDocs/playfab-docs/blob/HEAD/playfab-docs/multiplayer/lobby/unity-multiplayer-api-reference/PlayFab.Multiplayer/LobbyDisconnectingReason.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# LobbyDisconnectingReason

Reasons the client no longer has access to the Lobby.

```csharp
public enum LobbyDisconnectingReason : uint
```

## Values

| name | value | description |
| --- | --- | --- |
| NoLocalMembers | `0` | The client is no longer connected to the lobby because none of the client's local entities are members. |
| LobbyDeleted | `1` | The client is being disconnected from the lobby because the lobby's server owner has deleted the lobby. |

## See Also

* namespace [PlayFab.Multiplayer](../PlayFabMultiplayerSDK.md)
