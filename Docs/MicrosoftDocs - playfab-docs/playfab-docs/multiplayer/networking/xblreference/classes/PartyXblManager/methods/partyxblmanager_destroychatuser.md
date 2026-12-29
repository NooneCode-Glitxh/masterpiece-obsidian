---
type: guide
from: "MicrosoftDocs/playfab-docs"
source: "https://github.com/MicrosoftDocs/playfab-docs/blob/HEAD/playfab-docs/multiplayer/networking/xblreference/classes/PartyXblManager/methods/partyxblmanager_destroychatuser.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# PartyXblManager::DestroyChatUser  

Destroys a chat user.  

## Syntax  
  
```cpp
PartyError DestroyChatUser(  
    const PartyXblChatUser* chatUser  
)  
```  
  
### Parameters  
  
**`chatUser`** &nbsp; [PartyXblChatUser*](../../PartyXblChatUser/partyxblchatuser.md)  
  
The chat user object to be destroyed.  
  
  
### Return value  
PartyError
  
```c_partyErrorSuccess``` if the call succeeded or an error code otherwise. The human-readable form of the error code can be retrieved via [GetErrorMessage()](partyxblmanager_geterrormessage.md).
  
  
## Requirements  
  
**Header:** PartyXboxLive.h
  
## See also  
[PartyXblManager](../partyxblmanager.md)  

  
  
