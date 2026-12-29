---
type: guide
from: "MicrosoftDocs/playfab-docs"
source: "https://github.com/MicrosoftDocs/playfab-docs/blob/HEAD/playfab-docs/multiplayer/lobby/unity-multiplayer-api-reference/PlayFab.Multiplayer/Lobby/ConnectionString.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# Lobby.ConnectionString property

Gets the default connection string associated with the lobby.

```csharp
public string ConnectionString { get; }
```

## Return Value

The default connection string associated with the lobby.

## Remarks

If this lobby object was created by calling [`CreateAndJoinLobby`](../PlayFabMultiplayer/CreateAndJoinLobby.md), this method will return null until [`ProcessLobbyStateChanges`](../PlayFabMultiplayer/ProcessLobbyStateChanges.md) provides a successful [`OnLobbyCreateAndJoinCompleted`](../PlayFabMultiplayer/OnLobbyCreateAndJoinCompleted.md). If this lobby object was created by calling [`JoinLobby`](../PlayFabMultiplayer/JoinLobby.md), this method will return null until [`ProcessLobbyStateChanges`](../PlayFabMultiplayer/ProcessLobbyStateChanges.md) provides a successful [`OnLobbyJoinCompleted`](../PlayFabMultiplayer/OnLobbyJoinCompleted.md).

## See Also

* class [Lobby](../Lobby.md)
* namespace [PlayFab.Multiplayer](../../PlayFabMultiplayerSDK.md)
