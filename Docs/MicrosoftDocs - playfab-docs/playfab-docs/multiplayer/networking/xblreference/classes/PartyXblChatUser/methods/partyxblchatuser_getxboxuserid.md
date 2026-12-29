---
type: guide
from: "MicrosoftDocs/playfab-docs"
source: "https://github.com/MicrosoftDocs/playfab-docs/blob/HEAD/playfab-docs/multiplayer/networking/xblreference/classes/PartyXblChatUser/methods/partyxblchatuser_getxboxuserid.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# PartyXblChatUser::GetXboxUserId  

Gets the Xbox Live User Id associated with this user.  

## Syntax  
  
```cpp
PartyError GetXboxUserId(  
    uint64_t* xboxUserId  
)  
```  
  
### Parameters  
  
**`xboxUserId`** &nbsp; uint64_t*  
*output*  
  
The output Xbox Live User Id.  
  
  
### Return value  
PartyError
  
```c_partyErrorSuccess``` if the call succeeded or an error code otherwise. The human-readable form of the error code can be retrieved via [PartyXblManager::GetErrorMessage()](../../PartyXblManager/methods/partyxblmanager_geterrormessage.md).
  
  
## Requirements  
  
**Header:** PartyXboxLive.h
  
## See also  
[PartyXblChatUser](../partyxblchatuser.md)  

  
  
