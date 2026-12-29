---
type: guide
from: "MicrosoftDocs/playfab-docs"
source: "https://github.com/MicrosoftDocs/playfab-docs/blob/HEAD/playfab-docs/multiplayer/networking/reference/classes/PartyLocalChatControl/methods/partylocalchatcontrol_gettextchatoptions.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# PartyLocalChatControl::GetTextChatOptions  

Provides the text chat options associated with text chat for this chat control.  

## Syntax  
  
```cpp
PartyError GetTextChatOptions(  
    PartyTextChatOptions* options  
)  
```  
  
### Parameters  
  
**`options`** &nbsp; [PartyTextChatOptions*](../../../enums/partytextchatoptions.md)  
*output*  
  
Options associated with text chat.  
  
  
### Return value  
PartyError
  
```c_partyErrorSuccess``` if the call succeeded or an error code otherwise. The human-readable form of the error code can be retrieved via [PartyManager::GetErrorMessage()](../../PartyManager/methods/partymanager_geterrormessage.md).
  
  
## Requirements  
  
**Header:** Party.h
  
## See also  
[PartyLocalChatControl](../partylocalchatcontrol.md)  

  
  
