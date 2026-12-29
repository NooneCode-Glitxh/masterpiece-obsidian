---
type: guide
from: "MicrosoftDocs/playfab-docs"
source: "https://github.com/MicrosoftDocs/playfab-docs/blob/HEAD/playfab-docs/multiplayer/networking/xblreference/structs/partyxbllocalchatuserdestroyedstatechange.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# PartyXblLocalChatUserDestroyedStateChange  

Information specific to the *LocalChatUserDestroyed* type of state change.  

## Syntax  
  
```cpp
struct PartyXblLocalChatUserDestroyedStateChange : PartyXblStateChange {  
    PartyXblLocalChatUser* localChatUser;  
    PartyXblLocalChatUserDestroyedReason reason;  
    PartyError errorDetail;  
}  
```
  
### Members  
  
**`localChatUser`** &nbsp; [PartyXblLocalChatUser](../classes/PartyXblLocalChatUser/partyxbllocalchatuser.md)*  
  
The local chat user provided to the call associated with this state change.
  
**`reason`** &nbsp; [PartyXblLocalChatUserDestroyedReason](../enums/partyxbllocalchatuserdestroyedreason.md)  
  
The reason the local chat user was destroyed.
  
**`errorDetail`** &nbsp; [PartyError](../../reference/typedefs.md)  
  
A diagnostic value providing additional troubleshooting information regarding any potential error condition.
  
The human-readable form of this error detail can be retrieved via [PartyXblManager::GetErrorMessage()](../classes/PartyXblManager/methods/partyxblmanager_geterrormessage.md).
  
  
## Requirements  
  
**Header:** PartyXboxLive.h
  
## See also  
[PartyXboxLive members](../partyxboxlive_members.md)  

  
  
