---
type: guide
from: "MicrosoftDocs/playfab-docs"
source: "https://github.com/MicrosoftDocs/playfab-docs/blob/HEAD/playfab-docs/multiplayer/lobby/unity-multiplayer-api-reference/PlayFab.Multiplayer/Lobby/GetServerProperties.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# Lobby.GetServerProperties method

Get the dictionary of server property keys and values.

```csharp
public IDictionary<string, string> GetServerProperties()
```

## Return Value

The dictionary of lobby property keys and values

## Remarks

If this lobby isn't a client-owned lobby, no property value is returned.

This constructs a new Dictionary upon each API call so it shouldn't be called with high frequency.

If this lobby object is still in the process of asynchronously being joined via a call to [PlayFabMultiplayer.JoinLobbyAsServer()](../PlayFabMultiplayer.PlayFabMultiplayerServer/JoinLobbyAsServer.md), this method returns no keys.

## See Also

* class [Lobby](../Lobby.md)
* namespace [PlayFab.Multiplayer](../../PlayFabMultiplayerSDK.md)

