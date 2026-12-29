---
type: guide
from: "MicrosoftDocs/playfab-docs"
source: "https://github.com/MicrosoftDocs/playfab-docs/blob/HEAD/playfab-docs/multiplayer/networking/reference/enums/partytextchatfilterlevel.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# PartyTextChatFilterLevel  

The level of filtering that applies to incoming text chat when text moderation is enabled with [PartyLocalChatControl::SetTextChatOptions](../classes/PartyLocalChatControl/methods/partylocalchatcontrol_settextchatoptions.md).    

## Syntax  
  
```cpp
enum class PartyTextChatFilterLevel  : uint32_t  
{  
    FamilyFriendly = 0,  
    Medium = 1,  
    Mature = 2,  
}  
```  
  
## Constants  
  
| Constant | Description |
| --- | --- |
| FamilyFriendly | Text chat is filtered at a family-friendly level.<br/><br/> This value is the default when [PartyOption::TextChatFilterLevel](partyoption.md) hasn't been configured. |  
| Medium | Text chat is filtered at a medium level. |  
| Mature | Text chat is filtered at a mature level. |  
  
  
## Requirements  
  
**Header:** Party.h
  
## See also  
[Party members](../party_members.md)  
[PartyManager::SetOption](../classes/PartyManager/methods/partymanager_setoption.md)  
[PartyLocalChatControl::SetTextChatOptions](../classes/PartyLocalChatControl/methods/partylocalchatcontrol_settextchatoptions.md)
  
  
