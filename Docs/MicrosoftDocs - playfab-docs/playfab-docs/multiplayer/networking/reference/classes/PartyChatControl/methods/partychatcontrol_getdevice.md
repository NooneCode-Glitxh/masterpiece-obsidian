---
type: guide
from: "MicrosoftDocs/playfab-docs"
source: "https://github.com/MicrosoftDocs/playfab-docs/blob/HEAD/playfab-docs/multiplayer/networking/reference/classes/PartyChatControl/methods/partychatcontrol_getdevice.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# PartyChatControl::GetDevice  

Returns the device this chat control is associated with.  

## Syntax  
  
```cpp
PartyError GetDevice(  
    PartyDevice** device  
)  
```  
  
### Parameters  
  
**`device`** &nbsp; [PartyDevice**](../../PartyDevice/partydevice.md)  
*library-allocated output*  
  
The output device this chat control is associated with.  
  
  
### Return value  
PartyError
  
```c_partyErrorSuccess``` if the call succeeded or an error code otherwise. The human-readable form of the error code can be retrieved via [PartyManager::GetErrorMessage()](../../PartyManager/methods/partymanager_geterrormessage.md).
  
  
## Requirements  
  
**Header:** Party.h
  
## See also  
[PartyChatControl](../partychatcontrol.md)  

  
  
