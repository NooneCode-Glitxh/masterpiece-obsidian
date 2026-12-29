---
type: guide
from: "MicrosoftDocs/playfab-docs"
source: "https://github.com/MicrosoftDocs/playfab-docs/blob/HEAD/playfab-docs/multiplayer/networking/reference/enums/partylocaluserremovedreason.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# PartyLocalUserRemovedReason  

Reasons for removing a local user from a network.    

## Syntax  
  
```cpp
enum class PartyLocalUserRemovedReason    
{  
    AuthenticationFailed = 0,  
    RemoveLocalUser = 1,  
    DestroyLocalUser = 2,  
    DestroyNetwork = 3,  
}  
```  
  
## Constants  
  
| Constant | Description |
| --- | --- |
| AuthenticationFailed | The local user is being removed because [PartyNetwork::AuthenticateLocalUser()](../classes/PartyNetwork/methods/partynetwork_authenticatelocaluser.md) asynchronously failed. |  
| RemoveLocalUser | The local user is being removed because the title called [PartyNetwork::RemoveLocalUser()](../classes/PartyNetwork/methods/partynetwork_removelocaluser.md). |  
| DestroyLocalUser | The local user is being removed because the title called [PartyManager::DestroyLocalUser()](../classes/PartyManager/methods/partymanager_destroylocaluser.md). |  
| DestroyNetwork | The local user is being removed because the network is being destroyed. |  
  
  
## Requirements  
  
**Header:** Party.h
  
## See also  
[Party members](../party_members.md)  
[PartyNetwork::AuthenticateLocalUser](../classes/PartyNetwork/methods/partynetwork_authenticatelocaluser.md)  
[PartyNetwork::RemoveLocalUser](../classes/PartyNetwork/methods/partynetwork_removelocaluser.md)  
[PartyManager::DestroyLocalUser](../classes/PartyManager/methods/partymanager_destroylocaluser.md)
  
  
