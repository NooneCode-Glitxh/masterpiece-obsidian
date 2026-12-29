---
type: guide
from: "MicrosoftDocs/playfab-docs"
source: "https://github.com/MicrosoftDocs/playfab-docs/blob/HEAD/playfab-docs/multiplayer/networking/reference/classes/PartyTextToSpeechProfile/methods/partytexttospeechprofile_getidentifier.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# PartyTextToSpeechProfile::GetIdentifier  

Gets the unique identifier associated with this profile.  

## Syntax  
  
```cpp
PartyError GetIdentifier(  
    PartyString* identifier  
)  
```  
  
### Parameters  
  
**`identifier`** &nbsp; [PartyString*](../../../typedefs.md)  
*library-allocated output*  
  
The output unique identifier. The memory for the string remains valid for the lifetime of the profile.  
  
  
### Return value  
PartyError
  
```c_partyErrorSuccess``` if the call succeeded or an error code otherwise. The human-readable form of the error code can be retrieved via [PartyManager::GetErrorMessage()](../../PartyManager/methods/partymanager_geterrormessage.md).
  
  
## Requirements  
  
**Header:** Party.h
  
## See also  
[PartyTextToSpeechProfile](../partytexttospeechprofile.md)  
[PartyLocalChatControl::SetTextToSpeechProfile](../../PartyLocalChatControl/methods/partylocalchatcontrol_settexttospeechprofile.md)
  
  
