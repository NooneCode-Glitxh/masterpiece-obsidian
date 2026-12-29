---
type: guide
from: "MicrosoftDocs/playfab-docs"
source: "https://github.com/MicrosoftDocs/playfab-docs/blob/HEAD/playfab-docs/multiplayer/networking/reference/structs/partyconfigureaudiomanipulationrenderstreamcompletedstatechange.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# PartyConfigureAudioManipulationRenderStreamCompletedStateChange  

Information specific to the *ConfigureAudioManipulationRenderStreamCompleted* type of state change.  

## Syntax  
  
```cpp
struct PartyConfigureAudioManipulationRenderStreamCompletedStateChange : PartyStateChange {  
    PartyStateChangeResult result;  
    PartyError errorDetail;  
    PartyLocalChatControl* localChatControl;  
    PartyAudioManipulationSinkStreamConfiguration* configuration;  
    void* asyncIdentifier;  
}  
```
  
### Members  
  
**`result`** &nbsp; [PartyStateChangeResult](../enums/partystatechangeresult.md)  
  
Indicates that the operation Succeeded or the reason that it failed.
  
On success, the sink stream provided by [PartyLocalChatControl::GetAudioManipulationRenderStream()](../classes/PartyLocalChatControl/methods/partylocalchatcontrol_getaudiomanipulationrenderstream.md) will be updated.
  
**`errorDetail`** &nbsp; PartyError  
  
A diagnostic value providing additional troubleshooting information regarding any potential error condition.
  
The human-readable form of this error detail can be retrieved via [PartyManager::GetErrorMessage()](../classes/PartyManager/methods/partymanager_geterrormessage.md).
  
**`localChatControl`** &nbsp; [PartyLocalChatControl](../classes/PartyLocalChatControl/partylocalchatcontrol.md)*  
  
The chat control used in the call associated with this state change.
  
**`configuration`** &nbsp; [PartyAudioManipulationSinkStreamConfiguration](partyaudiomanipulationsinkstreamconfiguration.md)*  
  
The configuration provided to the call associated with this state change.
  
**`asyncIdentifier`** &nbsp; void*  
  
The async identifier provided to the call associated with this state change.
  
  
## Requirements  
  
**Header:** Party.h
  
## See also  
[Party members](../party_members.md)  
[PartyLocalChatControl::ConfigureAudioManipulationRenderStream](../classes/PartyLocalChatControl/methods/partylocalchatcontrol_configureaudiomanipulationrenderstream.md)
  
  
