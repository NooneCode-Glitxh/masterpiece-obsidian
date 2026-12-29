---
type: guide
from: "MicrosoftDocs/playfab-docs"
source: "https://github.com/MicrosoftDocs/playfab-docs/blob/HEAD/playfab-docs/multiplayer/networking/reference/classes/PartyLocalEndpoint/methods/partylocalendpoint_getlocaluser.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# PartyLocalEndpoint::GetLocalUser  

Gets the local user associated with this local endpoint.  

## Syntax  
  
```cpp
PartyError GetLocalUser(  
    PartyLocalUser** localUser  
)  
```  
  
### Parameters  
  
**`localUser`** &nbsp; [PartyLocalUser**](../../PartyLocalUser/partylocaluser.md)  
*library-allocated output, may return nullptr*  
  
The output local user associated with this local endpoint, or nullptr.  
  
  
### Return value  
PartyError
  
```c_partyErrorSuccess``` if the call succeeded or an error code otherwise. The human-readable form of the error code can be retrieved via [PartyManager::GetErrorMessage()](../../PartyManager/methods/partymanager_geterrormessage.md).
  
## Remarks  
  
If this endpoint isn't associated with a user, `localUser` is set to nullptr.
  
## Requirements  
  
**Header:** Party.h
  
## See also  
[PartyLocalEndpoint](../partylocalendpoint.md)  

  
  
