---
type: guide
from: "MicrosoftDocs/playfab-docs"
source: "https://github.com/MicrosoftDocs/playfab-docs/blob/HEAD/playfab-docs/multiplayer/lobby/unity-multiplayer-api-reference/PlayFab.Multiplayer/LobbyServerDataUpdate.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# LobbyServerDataUpdate class

A request to make an update to the associated server state of a client-owned lobby.

```csharp
public class LobbyServerDataUpdate
```

## Public Members

| name | description |
| --- | --- |
| [LobbyServerDataUpdate](LobbyServerDataUpdate/LobbyServerDataUpdate.md)() | The default constructor. |
| [NewServer](LobbyServerDataUpdate/NewServer.md) { get; set; } | An optional, new server to be associated with the client-owned lobby. |
| [SearchProperties](LobbyServerDataUpdate/SearchProperties.md) { get; set; } | The server properties to update. |

## See Also

* namespace [PlayFab.Multiplayer](../PlayFabMultiplayerSDK.md)

