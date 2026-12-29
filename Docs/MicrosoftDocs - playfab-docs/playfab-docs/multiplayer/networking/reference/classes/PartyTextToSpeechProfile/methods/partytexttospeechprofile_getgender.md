---
type: guide
from: "MicrosoftDocs/playfab-docs"
source: "https://github.com/MicrosoftDocs/playfab-docs/blob/HEAD/playfab-docs/multiplayer/networking/reference/classes/PartyTextToSpeechProfile/methods/partytexttospeechprofile_getgender.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# PartyTextToSpeechProfile::GetGender  

Gets the gender associated with this profile.  

## Syntax  
  
```cpp
PartyError GetGender(  
    PartyGender* gender  
)  
```  
  
### Parameters  
  
**`gender`** &nbsp; [PartyGender*](../../../enums/partygender.md)  
*output*  
  
The output profile gender.  
  
  
### Return value  
PartyError
  
```c_partyErrorSuccess``` if the call succeeded or an error code otherwise. The human-readable form of the error code can be retrieved via [PartyManager::GetErrorMessage()](../../PartyManager/methods/partymanager_geterrormessage.md).
  
  
## Requirements  
  
**Header:** Party.h
  
## See also  
[PartyTextToSpeechProfile](../partytexttospeechprofile.md)  

  
  
