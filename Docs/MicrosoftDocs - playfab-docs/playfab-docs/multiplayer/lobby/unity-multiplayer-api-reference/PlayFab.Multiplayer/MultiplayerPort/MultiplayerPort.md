---
type: guide
from: "MicrosoftDocs/playfab-docs"
source: "https://github.com/MicrosoftDocs/playfab-docs/blob/HEAD/playfab-docs/multiplayer/lobby/unity-multiplayer-api-reference/PlayFab.Multiplayer/MultiplayerPort/MultiplayerPort.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# MultiplayerPort constructor

A port used by a Playfab Multiplayer Server.

```csharp
public MultiplayerPort(string name, uint num, MultiplayerProtocolType protocolType)
```

| parameter | description |
| --- | --- |
| name | The name of the port as specified in the PlayFab Game Manager server settings. |
| num | The number for the port. |
| protocolType | The protocol for the port. |

## See Also

* enum [MultiplayerProtocolType](../MultiplayerProtocolType.md)
* class [MultiplayerPort](../MultiplayerPort.md)
* namespace [PlayFab.Multiplayer](../../PlayFabMultiplayerSDK.md)

