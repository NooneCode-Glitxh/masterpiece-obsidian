---
type: guide
from: "MicrosoftDocs/playfab-docs"
source: "https://github.com/MicrosoftDocs/playfab-docs/blob/HEAD/playfab-docs/multiplayer/lobby/unity-multiplayer-api-reference/PlayFab.Multiplayer/Lobby/Id.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# Lobby.Id property

Gets the ID of the Lobby.

```csharp
public string Id { get; }
```

## Return Value

Gets the ID of the Lobby.

## Remarks

If this lobby object was created by calling [`CreateAndJoinLobby`](../PlayFabMultiplayer/CreateAndJoinLobby.md) or [`JoinLobby`](../PlayFabMultiplayer/JoinLobby.md), this method will return null until [`ProcessLobbyStateChanges`](../PlayFabMultiplayer/ProcessLobbyStateChanges.md) provides a successful [`OnLobbyCreateAndJoinCompleted`](../PlayFabMultiplayer/OnLobbyCreateAndJoinCompleted.md) or [`OnLobbyJoinCompleted`](../PlayFabMultiplayer/OnLobbyJoinCompleted.md) respectively.

## See Also

* class [Lobby](../Lobby.md)
* namespace [PlayFab.Multiplayer](../../PlayFabMultiplayerSDK.md)

