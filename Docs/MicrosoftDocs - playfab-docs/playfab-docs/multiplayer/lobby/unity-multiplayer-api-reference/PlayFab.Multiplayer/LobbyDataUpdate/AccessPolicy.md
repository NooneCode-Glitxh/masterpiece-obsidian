---
type: guide
from: "MicrosoftDocs/playfab-docs"
source: "https://github.com/MicrosoftDocs/playfab-docs/blob/HEAD/playfab-docs/multiplayer/lobby/unity-multiplayer-api-reference/PlayFab.Multiplayer/LobbyDataUpdate/AccessPolicy.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# LobbyDataUpdate.AccessPolicy property

An optional, updated access policy for this lobby.

```csharp
public LobbyAccessPolicy? AccessPolicy { get; set; }
```

## Remarks

This value can only be updated by the current lobby owner.

## See Also

* enum [LobbyAccessPolicy](../LobbyAccessPolicy.md)
* class [LobbyDataUpdate](../LobbyDataUpdate.md)
* namespace [PlayFab.Multiplayer](../../PlayFabMultiplayerSDK.md)

