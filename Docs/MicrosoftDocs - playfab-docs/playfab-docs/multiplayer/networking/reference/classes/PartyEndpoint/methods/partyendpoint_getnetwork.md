---
type: guide
from: "MicrosoftDocs/playfab-docs"
source: "https://github.com/MicrosoftDocs/playfab-docs/blob/HEAD/playfab-docs/multiplayer/networking/reference/classes/PartyEndpoint/methods/partyendpoint_getnetwork.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# PartyEndpoint::GetNetwork  

Gets the network associated with this endpoint.  

## Syntax  
  
```cpp
PartyError GetNetwork(  
    PartyNetwork** network  
)  
```  
  
### Parameters  
  
**`network`** &nbsp; [PartyNetwork**](../../PartyNetwork/partynetwork.md)  
*library-allocated output*  
  
The output network associated with this endpoint.  
  
  
### Return value  
PartyError
  
```c_partyErrorSuccess``` if the call succeeded or an error code otherwise. The human-readable form of the error code can be retrieved via [PartyManager::GetErrorMessage()](../../PartyManager/methods/partymanager_geterrormessage.md).
  
  
## Requirements  
  
**Header:** Party.h
  
## See also  
[PartyEndpoint](../partyendpoint.md)  

  
  
