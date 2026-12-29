---
type: guide
from: "MicrosoftDocs/playfab-docs"
source: "https://github.com/MicrosoftDocs/playfab-docs/blob/HEAD/playfab-docs/multiplayer/lobby/unity-multiplayer-api-reference/PlayFab.Multiplayer/LobbySearchConfiguration/FriendsFilter.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# LobbySearchConfiguration.FriendsFilter property

A filter that, when provided, will constrain the lobby search operation to only those owned by the members of that player's various friend lists.

```csharp
public LobbySearchFriendsFilter FriendsFilter { get; }
```

## Remarks

If omitted, the search operation will search all available lobbies.

## See Also

* class [LobbySearchFriendsFilter](../LobbySearchFriendsFilter.md)
* class [LobbySearchConfiguration](../LobbySearchConfiguration.md)
* namespace [PlayFab.Multiplayer](../../PlayFabMultiplayerSDK.md)

