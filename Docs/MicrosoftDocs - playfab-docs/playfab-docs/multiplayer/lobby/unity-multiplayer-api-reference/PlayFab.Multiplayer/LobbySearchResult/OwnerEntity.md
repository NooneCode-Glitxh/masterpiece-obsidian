---
type: guide
from: "MicrosoftDocs/playfab-docs"
source: "https://github.com/MicrosoftDocs/playfab-docs/blob/HEAD/playfab-docs/multiplayer/lobby/unity-multiplayer-api-reference/PlayFab.Multiplayer/LobbySearchResult/OwnerEntity.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# LobbySearchResult.OwnerEntity property

The current owner of the lobby.

```csharp
public PFEntityKey OwnerEntity { get; }
```

## Remarks

`LobbySearchResult.OwnerEntity` may be null if the lobby doesn't currently have an owner.

## See Also

* class [PFEntityKey](../PFEntityKey.md)
* class [LobbySearchResult](../LobbySearchResult.md)
* namespace [PlayFab.Multiplayer](../../PlayFabMultiplayerSDK.md)

