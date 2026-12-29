---
type: guide
from: "MicrosoftDocs/playfab-docs"
source: "https://github.com/MicrosoftDocs/playfab-docs/blob/HEAD/playfab-docs/multiplayer/networking/xblreference/structs/partyxblaccessibilitysettings.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# PartyXblAccessibilitySettings  

Accessibility settings associated with an Xbox Live account.  

## Syntax  
  
```cpp
struct PartyXblAccessibilitySettings {  
    PartyBool speechToTextEnabled;  
    PartyBool textToSpeechEnabled;  
    char languageCode[c_maxLanguageCodeStringLength + 1];  
    PartyGender gender;  
}  
```
  
### Members  
  
**`speechToTextEnabled`** &nbsp; [PartyBool](../../reference/typedefs.md)  
  
True if the user has enabled speech to text in its Xbox Live settings
  
**`textToSpeechEnabled`** &nbsp; [PartyBool](../../reference/typedefs.md)  
  
True if the user has enabled text to speech in its Xbox Live settings
  
**`languageCode`** &nbsp; char[c_maxLanguageCodeStringLength + 1]  
  
Language code associated with this user's accessibility settings. Can be used as a hint when choosing the PartyTextToSpeechProfile for this user.
  
**`gender`** &nbsp; [PartyGender](../../reference/enums/partygender.md)  
  
Gender associated with this user's accessibility settings. Can be used as a hint when choosing the PartyTextToSpeechProfile for this user.
  
  
## Requirements  
  
**Header:** PartyXboxLive.h
  
## See also  
[PartyXboxLive members](../partyxboxlive_members.md)  

  
  
