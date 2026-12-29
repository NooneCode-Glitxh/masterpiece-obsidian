---
type: guide
from: "MicrosoftDocs/playfab-docs"
source: "https://github.com/MicrosoftDocs/playfab-docs/blob/HEAD/playfab-docs/multiplayer/lobby/unity-multiplayer-api-reference/PlayFab.Multiplayer/LobbyCreateConfiguration/MaxMemberCount.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# LobbyCreateConfiguration.MaxMemberCount property

The maximum number of members allowed in the new lobby.

```csharp
public uint MaxMemberCount { get; set; }
```

## Remarks

This value must be at least `PlayFabMultiplayer.LobbyMaxMemberCountLowerLimit` and no more than `PlayFabMultiplayer.LobbyMaxMemberCountUpperLimit`.

If a client would violate this limit by calling [`JoinLobby`](../PlayFabMultiplayer/JoinLobby.md) or [`AddMember`](../Lobby/AddMember.md), the operation will fail asynchronously.

## See Also

* class [LobbyCreateConfiguration](../LobbyCreateConfiguration.md)
* namespace [PlayFab.Multiplayer](../../PlayFabMultiplayerSDK.md)

