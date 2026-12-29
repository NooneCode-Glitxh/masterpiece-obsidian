---
type: guide
from: "MicrosoftDocs/playfab-docs"
source: "https://github.com/MicrosoftDocs/playfab-docs/blob/HEAD/playfab-docs/multiplayer/lobby/unity-multiplayer-api-reference/PlayFab.Multiplayer/LobbyServerDataUpdate/SearchProperties.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# LobbyServerDataUpdate.SearchProperties property

The server properties to update.

```csharp
public IDictionary<string, string> SearchProperties { get; set; }
```

## Remarks

There might only be `PFLobbyMaxServerPropertyCount` concurrent properties at any given time. Therefore, at most, twice that many unique properties can be specified in this update if half of those properties are being deleted.

If the property limits are violated, the entire update operation fails.

## See Also

* class [LobbyServerDataUpdate](../LobbyServerDataUpdate.md)
* namespace [PlayFab.Multiplayer](../../PlayFabMultiplayerSDK.md)

