---
type: guide
from: "MicrosoftDocs/playfab-docs"
source: "https://github.com/MicrosoftDocs/playfab-docs/blob/HEAD/playfab-docs/multiplayer/lobby/unity-multiplayer-api-reference/PlayFab.Multiplayer/MultiplayerServerDetails/MultiplayerServerDetails.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# MultiplayerServerDetails constructor

Details about a Playfab Multiplayer Server.

```csharp
public MultiplayerServerDetails(string fqdn, string ipv4Address, IList<MultiplayerPort> ports, 
    string region)
```

| parameter | description |
| --- | --- |
| fqdn | The fully qualified domain name of the virtual machine that is hosting this multiplayer server. |
| ipv4Address | The IPv4 address of the virtual machine that is hosting this multiplayer server. |
| ports | The ports the multiplayer server uses. |
| region | The server's region. |

## See Also

* class [MultiplayerPort](../MultiplayerPort.md)
* class [MultiplayerServerDetails](../MultiplayerServerDetails.md)
* namespace [PlayFab.Multiplayer](../../PlayFabMultiplayerSDK.md)

