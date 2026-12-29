---
type: guide
from: "MicrosoftDocs/playfab-docs"
source: "https://github.com/MicrosoftDocs/playfab-docs/blob/HEAD/playfab-docs/multiplayer/networking/reference/structs/partylocalchataudioinputchangedstatechange.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# PartyLocalChatAudioInputChangedStateChange  

Information specific to the *LocalChatAudioInputChanged* type of state change.  

## Syntax  
  
```cpp
struct PartyLocalChatAudioInputChangedStateChange : PartyStateChange {  
    PartyLocalChatControl* localChatControl;  
    PartyAudioInputState state;  
    PartyError errorDetail;  
}  
```
  
### Members  
  
**`localChatControl`** &nbsp; [PartyLocalChatControl](../classes/PartyLocalChatControl/partylocalchatcontrol.md)*  
  
The local chat control which had an audio input state change.
  
**`state`** &nbsp; [PartyAudioInputState](../enums/partyaudioinputstate.md)  
  
Indicates the new state of the audio input associated with the chat control.
  
**`errorDetail`** &nbsp; PartyError  
  
A diagnostic value providing additional troubleshooting information regarding any potential error condition.
  
The human-readable form of this error detail can be retrieved via [PartyManager::GetErrorMessage()](../classes/PartyManager/methods/partymanager_geterrormessage.md).
  
  
## Requirements  
  
**Header:** Party.h
  
## See also  
[Party members](../party_members.md)  
[PartyLocalChatControl::SetAudioInput](../classes/PartyLocalChatControl/methods/partylocalchatcontrol_setaudioinput.md)
  
  
