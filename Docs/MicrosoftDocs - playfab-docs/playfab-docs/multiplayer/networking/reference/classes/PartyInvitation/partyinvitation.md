---
type: guide
from: "MicrosoftDocs/playfab-docs"
source: "https://github.com/MicrosoftDocs/playfab-docs/blob/HEAD/playfab-docs/multiplayer/networking/reference/classes/PartyInvitation/partyinvitation.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# PartyInvitation  

Represents an invitation used to authenticate a user into a network.  

## Syntax  
  
```cpp  
class PartyInvitation  
```  
  
## Public Methods  
  
| Name | Description |  
| --- | --- |  
| [GetCreatorEntityId](methods/partyinvitation_getcreatorentityid.md) | Gets the PlayFab Entity ID of the user that created this invitation or nullptr if this invitation was generated as part of a [PartyManager::CreateNewNetwork()](../PartyManager/methods/partymanager_createnewnetwork.md) operation. |  
| [GetInvitationConfiguration](methods/partyinvitation_getinvitationconfiguration.md) | Gets this invitation's configuration. |  
| [GetCustomContext](methods/partyinvitation_getcustomcontext.md) | Retrieves the app's private, custom pointer-sized context value previously associated with this invitation object. |  
| [SetCustomContext](methods/partyinvitation_setcustomcontext.md) | Configures an optional, custom pointer-sized context value with this invitation object. |  

  
  
## Requirements  
  
**Header:** Party.h
  
## See also  
[Party members](../../party_members.md)  
[PartyManager::CreateNewNetwork](../PartyManager/methods/partymanager_createnewnetwork.md)  
[PartyNetwork::CreateInvitation](../PartyNetwork/methods/partynetwork_createinvitation.md)  
[PartyNetwork::AuthenticateLocalUser](../PartyNetwork/methods/partynetwork_authenticatelocaluser.md)  
[PartyInvitationConfiguration](../../structs/partyinvitationconfiguration.md)
  
  
  
