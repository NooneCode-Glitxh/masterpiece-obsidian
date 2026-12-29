---
type: guide
from: "MicrosoftDocs/playfab-docs"
source: "https://github.com/MicrosoftDocs/playfab-docs/blob/HEAD/playfab-docs/multiplayer/networking/reference/structs/partyremotedevicecreatedstatechange.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# PartyRemoteDeviceCreatedStateChange  

Information specific to the *RemoteDeviceCreated* type of state change.  

## Syntax  
  
```cpp
struct PartyRemoteDeviceCreatedStateChange : PartyStateChange {  
    PartyDevice* device;  
}  
```
  
### Members  
  
**`device`** &nbsp; [PartyDevice](../classes/PartyDevice/partydevice.md)*  
  
The device that was created.
  
## Remarks  
  
This state change indicates that the device was just created.
  
## Requirements  
  
**Header:** Party.h
  
## See also  
[Party members](../party_members.md)  

  
  
