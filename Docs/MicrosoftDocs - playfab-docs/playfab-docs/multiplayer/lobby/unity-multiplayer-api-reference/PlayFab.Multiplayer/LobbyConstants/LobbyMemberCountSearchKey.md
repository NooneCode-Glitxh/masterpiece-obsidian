---
type: guide
from: "MicrosoftDocs/playfab-docs"
source: "https://github.com/MicrosoftDocs/playfab-docs/blob/HEAD/playfab-docs/multiplayer/lobby/unity-multiplayer-api-reference/PlayFab.Multiplayer/LobbyConstants/LobbyMemberCountSearchKey.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# LobbyConstants.LobbyMemberCountSearchKey field

A special, predefined search key, which can be used in the [`FilterString`](../LobbySearchConfiguration/FilterString.md) filtering and sorting strings to search for lobbies based on the current number of members in the lobby.

```csharp
public static readonly string LobbyMemberCountSearchKey;
```

## Remarks

Example: "lobby/memberCount lt 5"

## See Also

* class [LobbyConstants](../LobbyConstants.md)
* namespace [PlayFab.Multiplayer](../../PlayFabMultiplayerSDK.md)

