---
type: guide
from: "MicrosoftDocs/playfab-docs"
source: "https://github.com/MicrosoftDocs/playfab-docs/blob/HEAD/playfab-docs/multiplayer/networking/xblreference/enums/partyxblcrossnetworkcommunicationprivacysetting.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# PartyXblCrossNetworkCommunicationPrivacySetting  

Possible cross-network communication privacy settings for a local Xbox Live user.    

## Syntax  
  
```cpp
enum class PartyXblCrossNetworkCommunicationPrivacySetting    
{  
    Allowed = 0,  
    FriendsOnly = 1,  
    Disallowed = 2,  
}  
```  
  
## Constants  
  
| Constant | Description |
| --- | --- |
| Allowed | Communication with cross-network users is allowed with no restriction for this user. |  
| FriendsOnly | Communication with cross-network users is restricted to friends only for this user. |  
| Disallowed | Communication with cross-network users is not allowed for this user. |  
  
## Remarks  
  
A cross-network user is defined as a user of a non-Xbox Live gaming network.
  
## Requirements  
  
**Header:** PartyXboxLive.h
  
## See also  
[PartyXboxLive members](../partyxboxlive_members.md)  

  
  
