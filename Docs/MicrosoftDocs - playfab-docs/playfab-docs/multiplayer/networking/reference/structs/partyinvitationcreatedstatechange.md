---
type: guide
from: "MicrosoftDocs/playfab-docs"
source: "https://github.com/MicrosoftDocs/playfab-docs/blob/HEAD/playfab-docs/multiplayer/networking/reference/structs/partyinvitationcreatedstatechange.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# PartyInvitationCreatedStateChange  

Information specific to the *InvitationCreated* type of state change.  

## Syntax  
  
```cpp
struct PartyInvitationCreatedStateChange : PartyStateChange {  
    PartyNetwork* network;  
    PartyInvitation* invitation;  
}  
```
  
### Members  
  
**`network`** &nbsp; [PartyNetwork](../classes/PartyNetwork/partynetwork.md)*  
  
The network of the invitation that was created.
  
**`invitation`** &nbsp; [PartyInvitation](../classes/PartyInvitation/partyinvitation.md)*  
  
The invitation that was created.
  
Upon receiving this state change, the invitation object will be queryable via [PartyNetwork::GetInvitations()](../classes/PartyNetwork/methods/partynetwork_getinvitations.md).
  
  
## Requirements  
  
**Header:** Party.h
  
## See also  
[Party members](../party_members.md)  

  
  
