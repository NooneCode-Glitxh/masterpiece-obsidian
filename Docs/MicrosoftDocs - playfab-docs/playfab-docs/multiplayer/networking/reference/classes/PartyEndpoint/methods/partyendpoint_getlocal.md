---
type: guide
from: "MicrosoftDocs/playfab-docs"
source: "https://github.com/MicrosoftDocs/playfab-docs/blob/HEAD/playfab-docs/multiplayer/networking/reference/classes/PartyEndpoint/methods/partyendpoint_getlocal.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# PartyEndpoint::GetLocal  

Gets the [PartyLocalEndpoint](../../PartyLocalEndpoint/partylocalendpoint.md) version of this endpoint.  

## Syntax  
  
```cpp
PartyError GetLocal(  
    PartyLocalEndpoint** localEndpoint  
)  
```  
  
### Parameters  
  
**`localEndpoint`** &nbsp; [PartyLocalEndpoint**](../../PartyLocalEndpoint/partylocalendpoint.md)  
*library-allocated output, may return nullptr*  
  
The output local version of this endpoint object, or nullptr if this is not a local endpoint.  
  
  
### Return value  
PartyError
  
```c_partyErrorSuccess``` if the call succeeded or an error code otherwise. The human-readable form of the error code can be retrieved via [PartyManager::GetErrorMessage()](../../PartyManager/methods/partymanager_geterrormessage.md).
  
  
## Requirements  
  
**Header:** Party.h
  
## See also  
[PartyEndpoint](../partyendpoint.md)  

  
  
