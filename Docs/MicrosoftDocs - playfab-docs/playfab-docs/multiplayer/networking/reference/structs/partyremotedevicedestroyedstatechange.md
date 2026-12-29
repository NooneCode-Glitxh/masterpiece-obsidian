---
type: guide
from: "MicrosoftDocs/playfab-docs"
source: "https://github.com/MicrosoftDocs/playfab-docs/blob/HEAD/playfab-docs/multiplayer/networking/reference/structs/partyremotedevicedestroyedstatechange.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# PartyRemoteDeviceDestroyedStateChange  

Information specific to the *RemoteDeviceDestroyed* type of state change.  

## Syntax  
  
```cpp
struct PartyRemoteDeviceDestroyedStateChange : PartyStateChange {  
    PartyDevice* device;  
}  
```
  
### Members  
  
**`device`** &nbsp; [PartyDevice](../classes/PartyDevice/partydevice.md)*  
  
The device that was destroyed.
  
## Remarks  
  
This state change is generated when device has left all networks.
  
## Requirements  
  
**Header:** Party.h
  
## See also  
[Party members](../party_members.md)  

  
  
