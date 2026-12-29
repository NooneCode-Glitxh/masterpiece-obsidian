---
type: guide
from: "MicrosoftDocs/playfab-docs"
source: "https://github.com/MicrosoftDocs/playfab-docs/blob/HEAD/playfab-docs/multiplayer/lobby/unity-multiplayer-api-reference/PlayFab.Multiplayer/Lobby/GetLobbyProperties.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# Lobby.GetLobbyProperties method

Get the dictionary of lobby property keys and values

```csharp
public IDictionary<string, string> GetLobbyProperties()
```

## Return Value

The dictionary of lobby property keys and values

## Remarks

Lobby properties are only visible to members of the lobby.

This constructs a new Dictionary upon each API call so it should not be called with high frequency

If this lobby object is still in the process of asynchronously being created or joined via a call to [`CreateAndJoinLobby`](../PlayFabMultiplayer/CreateAndJoinLobby.md) or [`JoinLobby`](../PlayFabMultiplayer/JoinLobby.md), this method returns no keys.

## See Also

* class [Lobby](../Lobby.md)
* namespace [PlayFab.Multiplayer](../../PlayFabMultiplayerSDK.md)

