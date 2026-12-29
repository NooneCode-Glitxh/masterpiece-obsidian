---
type: guide
from: "MicrosoftDocs/playfab-docs"
source: "https://github.com/MicrosoftDocs/playfab-docs/blob/HEAD/playfab-docs/multiplayer/networking/xblreference/structs/partyxblcreatelocalchatusercompletedstatechange.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# PartyXblCreateLocalChatUserCompletedStateChange  

Information specific to the *CreateLocalChatUserCompleted* type of state change.  

## Syntax  
  
```cpp
struct PartyXblCreateLocalChatUserCompletedStateChange : PartyXblStateChange {  
    PartyXblStateChangeResult result;  
    PartyError errorDetail;  
    void* asyncIdentifier;  
    PartyXblLocalChatUser* localChatUser;  
}  
```
  
### Members  
  
**`result`** &nbsp; [PartyXblStateChangeResult](../enums/partyxblstatechangeresult.md)  
  
Indicates that the local chat user creation operation Succeeded or provides the reason that it failed.
  
**`errorDetail`** &nbsp; [PartyError](../../reference/typedefs.md)  
  
A diagnostic value providing additional troubleshooting information regarding any potential error condition.
  
**`asyncIdentifier`** &nbsp; void*  
  
The async identifier provided to the call associated with this state change.
  
**`localChatUser`** &nbsp; [PartyXblLocalChatUser](../classes/PartyXblLocalChatUser/partyxbllocalchatuser.md)*  
  
The local chat user that was created.
  
  
## Requirements  
  
**Header:** PartyXboxLive.h
  
## See also  
[PartyXboxLive members](../partyxboxlive_members.md)  

  
  
