---
type: guide
from: "MicrosoftDocs/playfab-docs"
source: "https://github.com/MicrosoftDocs/playfab-docs/blob/HEAD/playfab-docs/multiplayer/lobby/playfabmultiplayerreference-cpp/pflobby/structs/pflobbyinvitelistenerstatuschangedstatechange.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# PFLobbyInviteListenerStatusChangedStateChange  

Information specific to the *InviteListenerStatusChanged* type of state change.  

## Syntax  
  
```cpp
struct PFLobbyInviteListenerStatusChangedStateChange : PFLobbyStateChange {  
    PFEntityKey listeningEntity;  
}  
```
  
### Members  
  
**`listeningEntity`** &nbsp; [PFEntityKey](../../pfmultiplayer/pfentitykey_clientsdk.md)  
  
The entity associated with the invite listener.
  
  
## Requirements  
  
**Header:** PFLobby.h
  
## See also  
[PFLobby members](../pflobby_members.md)  

  
  
