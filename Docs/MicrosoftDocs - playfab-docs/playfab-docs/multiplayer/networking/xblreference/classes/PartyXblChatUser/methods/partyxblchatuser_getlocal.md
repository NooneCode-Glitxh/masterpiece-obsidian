---
type: guide
from: "MicrosoftDocs/playfab-docs"
source: "https://github.com/MicrosoftDocs/playfab-docs/blob/HEAD/playfab-docs/multiplayer/networking/xblreference/classes/PartyXblChatUser/methods/partyxblchatuser_getlocal.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# PartyXblChatUser::GetLocal  

Gets the PartyXblLocalChatUser version of this chat user.  

## Syntax  
  
```cpp
PartyError GetLocal(  
    PartyXblLocalChatUser** localChatUser  
)  
```  
  
### Parameters  
  
**`localChatUser`** &nbsp; [PartyXblLocalChatUser**](../../PartyXblLocalChatUser/partyxbllocalchatuser.md)  
*library-allocated output, may return nullptr*  
  
The output local version of this chat user object, or nullptr if this is not a local chat user.  
  
  
### Return value  
PartyError
  
```c_partyErrorSuccess``` if the call succeeded or an error code otherwise. The human-readable form of the error code can be retrieved via [PartyXblManager::GetErrorMessage()](../../PartyXblManager/methods/partyxblmanager_geterrormessage.md).
  
  
## Requirements  
  
**Header:** PartyXboxLive.h
  
## See also  
[PartyXblChatUser](../partyxblchatuser.md)  

  
  
