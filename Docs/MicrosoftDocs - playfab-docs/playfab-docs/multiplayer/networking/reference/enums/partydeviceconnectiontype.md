---
type: guide
from: "MicrosoftDocs/playfab-docs"
source: "https://github.com/MicrosoftDocs/playfab-docs/blob/HEAD/playfab-docs/multiplayer/networking/reference/enums/partydeviceconnectiontype.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# PartyDeviceConnectionType  

The type of connection used for transmitting endpoint message or chat data to a device.    

## Syntax  
  
```cpp
enum class PartyDeviceConnectionType    
{  
    RelayServer = 0,  
    DirectPeerConnection = 1,  
}  
```  
  
## Constants  
  
| Constant | Description |
| --- | --- |
| RelayServer | All communication is transmitted via a transparent cloud relay server. |  
| DirectPeerConnection | All communication is transmitted using a direct peer-to-peer connection. |  
  
  
## Requirements  
  
**Header:** Party.h
  
## See also  
[Party members](../party_members.md)  
[PartyNetwork::GetDeviceConnectionType](../classes/PartyNetwork/methods/partynetwork_getdeviceconnectiontype.md)
  
  
