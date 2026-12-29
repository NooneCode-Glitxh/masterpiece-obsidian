---
type: guide
from: "MicrosoftDocs/playfab-docs"
source: "https://github.com/MicrosoftDocs/playfab-docs/blob/HEAD/playfab-docs/multiplayer/networking/reference/structs/partychatcontrolcreatedstatechange.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# PartyChatControlCreatedStateChange  

Information specific to the *ChatControlCreated* type of state change.  

## Syntax  
  
```cpp
struct PartyChatControlCreatedStateChange : PartyStateChange {  
    PartyChatControl* chatControl;  
}  
```
  
### Members  
  
**`chatControl`** &nbsp; [PartyChatControl](../classes/PartyChatControl/partychatcontrol.md)*  
  
The chat control that was created.
  
  
## Requirements  
  
**Header:** Party.h
  
## See also  
[Party members](../party_members.md)  
[PartyLocalDevice::CreateChatControl](../classes/PartyLocalDevice/methods/partylocaldevice_createchatcontrol.md)
  
  
