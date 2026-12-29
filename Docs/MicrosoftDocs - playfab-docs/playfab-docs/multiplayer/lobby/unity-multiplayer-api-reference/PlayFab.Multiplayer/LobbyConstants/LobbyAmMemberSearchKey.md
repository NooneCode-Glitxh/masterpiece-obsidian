---
type: guide
from: "MicrosoftDocs/playfab-docs"
source: "https://github.com/MicrosoftDocs/playfab-docs/blob/HEAD/playfab-docs/multiplayer/lobby/unity-multiplayer-api-reference/PlayFab.Multiplayer/LobbyConstants/LobbyAmMemberSearchKey.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# LobbyConstants.LobbyAmMemberSearchKey field

A special, predefined search key, which can be used in the [`FilterString`](../LobbySearchConfiguration/FilterString.md) filtering string to search for lobbies that you're currently a member of.

```csharp
public static readonly string LobbyAmMemberSearchKey;
```

## Remarks

Example: "lobby/amMember eq true"

## See Also

* class [LobbyConstants](../LobbyConstants.md)
* namespace [PlayFab.Multiplayer](../../PlayFabMultiplayerSDK.md)

