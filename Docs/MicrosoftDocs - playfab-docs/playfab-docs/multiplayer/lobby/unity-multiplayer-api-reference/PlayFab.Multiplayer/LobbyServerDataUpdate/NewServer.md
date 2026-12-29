---
type: guide
from: "MicrosoftDocs/playfab-docs"
source: "https://github.com/MicrosoftDocs/playfab-docs/blob/HEAD/playfab-docs/multiplayer/lobby/unity-multiplayer-api-reference/PlayFab.Multiplayer/LobbyServerDataUpdate/NewServer.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# LobbyServerDataUpdate.NewServer property

An optional, new server to be associated with the client-owned lobby.

```csharp
public PFEntityKey NewServer { get; set; }
```

## Remarks

If specified, this entity must be a game_server entity.

There can only be one server associated with a lobby at a time. Setting a new server here replaces the currently associated server in the lobby.

## See Also

* class [PFEntityKey](../PFEntityKey.md)
* class [LobbyServerDataUpdate](../LobbyServerDataUpdate.md)
* namespace [PlayFab.Multiplayer](../../PlayFabMultiplayerSDK.md)

