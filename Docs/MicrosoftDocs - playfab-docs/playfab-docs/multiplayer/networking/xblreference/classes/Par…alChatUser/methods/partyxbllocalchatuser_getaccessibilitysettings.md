---
type: guide
from: "MicrosoftDocs/playfab-docs"
source: "https://github.com/MicrosoftDocs/playfab-docs/blob/HEAD/playfab-docs/multiplayer/networking/xblreference/classes/PartyXblLocalChatUser/methods/partyxbllocalchatuser_getaccessibilitysettings.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# PartyXblLocalChatUser::GetAccessibilitySettings  

Returns the accessibility settings associated with this chat user.  

## Syntax  
  
```cpp
PartyError GetAccessibilitySettings(  
    PartyXblAccessibilitySettings* settings  
)  
```  
  
### Parameters  
  
**`settings`** &nbsp; [PartyXblAccessibilitySettings*](../../../structs/partyxblaccessibilitysettings.md)  
*output*  
  
The output accessibility settings.  
  
  
### Return value  
PartyError
  
```c_partyErrorSuccess``` if the call succeeded or an error code otherwise. The human-readable form of the error code can be retrieved via [PartyXblManager::GetErrorMessage()](../../PartyXblManager/methods/partyxblmanager_geterrormessage.md).
  
## Remarks  
  
This function will fail until a [PartyXblCreateLocalChatUserCompletedStateChange](../../../structs/partyxblcreatelocalchatusercompletedstatechange.md) is provided by [PartyXblManager::StartProcessingStateChanges()](../../PartyXblManager/methods/partyxblmanager_startprocessingstatechanges.md).
  
## Requirements  
  
**Header:** PartyXboxLive.h
  
## See also  
[PartyXblLocalChatUser](../partyxbllocalchatuser.md)  
[PartyXblCreateLocalChatUserCompletedStateChange](../../../structs/partyxblcreatelocalchatusercompletedstatechange.md)
  
  
