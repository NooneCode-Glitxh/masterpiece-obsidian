---
type: guide
from: "MicrosoftDocs/playfab-docs"
source: "https://github.com/MicrosoftDocs/playfab-docs/blob/HEAD/playfab-docs/multiplayer/networking/xblreference/classes/PartyXblLocalChatUser/methods/partyxbllocalchatuser_getcrossnetworkcommunicationprivacysetting.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# PartyXblLocalChatUser::GetCrossNetworkCommunicationPrivacySetting  

Gets the cross-network communication privacy setting for this chat user.  

## Syntax  
  
```cpp
PartyError GetCrossNetworkCommunicationPrivacySetting(  
    PartyXblCrossNetworkCommunicationPrivacySetting* setting  
)  
```  
  
### Parameters  
  
**`setting`** &nbsp; [PartyXblCrossNetworkCommunicationPrivacySetting*](../../../enums/partyxblcrossnetworkcommunicationprivacysetting.md)  
*output*  
  
The output cross-network communication privacy setting.  
  
  
### Return value  
PartyError
  
```c_partyErrorSuccess``` if the call succeeded or an error code otherwise. The human-readable form of the error code can be retrieved via [PartyXblManager::GetErrorMessage()](../../PartyXblManager/methods/partyxblmanager_geterrormessage.md).
  
## Remarks  
  
A cross-network user is defined as a user of a non-Xbox Live gaming network.
  
## Requirements  
  
**Header:** PartyXboxLive.h
  
## See also  
[PartyXblLocalChatUser](../partyxbllocalchatuser.md)  

  
  
