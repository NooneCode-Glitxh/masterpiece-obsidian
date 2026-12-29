---
type: guide
from: "MicrosoftDocs/playfab-docs"
source: "https://github.com/MicrosoftDocs/playfab-docs/blob/HEAD/playfab-docs/multiplayer/networking/xblreference/structs/partyxblrequiredchatpermissioninfochangedstatechange.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# PartyXblRequiredChatPermissionInfoChangedStateChange  

Information specific to the *RequiredChatPermissionInfoChanged* type of state change.  

## Syntax  
  
```cpp
struct PartyXblRequiredChatPermissionInfoChangedStateChange : PartyXblStateChange {  
    PartyXblLocalChatUser* localChatUser;  
    PartyXblChatUser* targetChatUser;  
}  
```
  
### Members  
  
**`localChatUser`** &nbsp; [PartyXblLocalChatUser](../classes/PartyXblLocalChatUser/partyxbllocalchatuser.md)*  
  
The local chat user for which the chat permission info applies to.
  
**`targetChatUser`** &nbsp; [PartyXblChatUser](../classes/PartyXblChatUser/partyxblchatuser.md)*  
  
The chat user the chat permission info should be applied to.
  
## Remarks  
  
Use [PartyXblLocalChatUser::GetRequiredChatPermissionInfo()](../classes/PartyXblLocalChatUser/methods/partyxbllocalchatuser_getrequiredchatpermissioninfo.md) with the ```targetChatUser``` provided in this state change to get the new chat permission information.
  
## Requirements  
  
**Header:** PartyXboxLive.h
  
## See also  
[PartyXboxLive members](../partyxboxlive_members.md)  

  
  
