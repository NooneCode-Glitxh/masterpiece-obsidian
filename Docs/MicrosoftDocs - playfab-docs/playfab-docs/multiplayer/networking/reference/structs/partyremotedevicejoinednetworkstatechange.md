---
type: guide
from: "MicrosoftDocs/playfab-docs"
source: "https://github.com/MicrosoftDocs/playfab-docs/blob/HEAD/playfab-docs/multiplayer/networking/reference/structs/partyremotedevicejoinednetworkstatechange.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# PartyRemoteDeviceJoinedNetworkStateChange  

Information specific to the *RemoteDeviceJoinedNetwork* type of state change.  

## Syntax  
  
```cpp
struct PartyRemoteDeviceJoinedNetworkStateChange : PartyStateChange {  
    PartyDevice* device;  
    PartyNetwork* network;  
}  
```
  
### Members  
  
**`device`** &nbsp; [PartyDevice](../classes/PartyDevice/partydevice.md)*  
  
The device that joined.
  
**`network`** &nbsp; [PartyNetwork](../classes/PartyNetwork/partynetwork.md)*  
  
The network that was joined.
  
## Remarks  
  
This state change indicates that the device has just joined the network.
  
## Requirements  
  
**Header:** Party.h
  
## See also  
[Party members](../party_members.md)  

  
  
