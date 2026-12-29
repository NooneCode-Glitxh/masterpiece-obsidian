---
type: guide
from: "MicrosoftDocs/playfab-docs"
source: "https://github.com/MicrosoftDocs/playfab-docs/blob/HEAD/playfab-docs/multiplayer/networking/reference/enums/partyinvitationrevocability.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# PartyInvitationRevocability  

Options for who may revoke an invitation.    

## Syntax  
  
```cpp
enum class PartyInvitationRevocability    
{  
    Creator = 0,  
    Anyone = 1,  
}  
```  
  
## Constants  
  
| Constant | Description |
| --- | --- |
| Creator | The invitation may only be revoked by the PartyLocalUser that created the invitation. |  
| Anyone | The invitation may be revoked by any authenticated user in the network. |  
  
  
## Requirements  
  
**Header:** Party.h
  
## See also  
[Party members](../party_members.md)  
[PartyNetwork::RevokeInvitation](../classes/PartyNetwork/methods/partynetwork_revokeinvitation.md)  
[PartyInvitation](../classes/PartyInvitation/partyinvitation.md)  
[PartyLocalUser](../classes/PartyLocalUser/partylocaluser.md)
  
  
