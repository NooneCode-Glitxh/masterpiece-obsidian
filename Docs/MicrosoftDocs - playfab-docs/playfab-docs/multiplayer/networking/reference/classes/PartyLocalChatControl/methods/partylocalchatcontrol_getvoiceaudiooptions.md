---
type: guide
from: "MicrosoftDocs/playfab-docs"
source: "https://github.com/MicrosoftDocs/playfab-docs/blob/HEAD/playfab-docs/multiplayer/networking/reference/classes/PartyLocalChatControl/methods/partylocalchatcontrol_getvoiceaudiooptions.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# PartyLocalChatControl::GetVoiceAudioOptions  

Provides the voice audio options associated with this chat control.  

## Syntax  
  
```cpp
PartyError GetVoiceAudioOptions(  
    PartyVoiceAudioOptions* options  
)  
```  
  
### Parameters  
  
**`options`** &nbsp; [PartyVoiceAudioOptions*](../../../enums/partyvoiceaudiooptions.md)  
*output*  
  
The voice audio options.  
  
  
### Return value  
PartyError
  
```c_partyErrorSuccess``` if the call succeeded or an error code otherwise. The human-readable form of the error code can be retrieved via [PartyManager::GetErrorMessage()](../../PartyManager/methods/partymanager_geterrormessage.md).
  
## Remarks  
  
This function is only supported on Android and iOS. Calls on other platforms will fail.
  
## Requirements  
  
**Header:** Party.h
  
## See also  
[PartyLocalChatControl](../partylocalchatcontrol.md)  

  
  
