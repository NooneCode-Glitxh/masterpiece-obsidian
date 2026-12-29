---
type: guide
from: "MicrosoftDocs/playfab-docs"
source: "https://github.com/MicrosoftDocs/playfab-docs/blob/HEAD/playfab-docs/multiplayer/lobby/unity-multiplayer-api-reference/PlayFab.Multiplayer/Lobby/LeaveAsServer.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# Lobby.LeaveAsServer method

Requests that the server leave the client-owned lobby it's currently in.

```csharp
public void LeaveAsServer()
```

## Remarks

This method queues an asynchronous operation to exit the client-owned lobby. On completion, a [PlayFabMultiplayer.PlayFabMultiplayerServer.OnServerLobbyLeaveAsServerCompleted](../PlayFabMultiplayer.PlayFabMultiplayerServer.md) is provided indicating that the operation completed.

This operation is restricted to client-owned lobbies that are using connections.

Any server-owned data previously added to the lobby is NOT automatically deleted when the server leaves the lobby. If there's a desire to also delete the serverData, it should be explicitly done by calling [PlayFabMultiplayer.PostUpdateAsServer](PostUpdateAsServer.md) before leaving the lobby.

## See Also

* class [Lobby](../Lobby.md)
* namespace [PlayFab.Multiplayer](../../PlayFabMultiplayerSDK.md)

