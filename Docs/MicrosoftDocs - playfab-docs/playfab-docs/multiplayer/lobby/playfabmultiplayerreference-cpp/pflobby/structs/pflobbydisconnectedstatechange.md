---
type: guide
from: "MicrosoftDocs/playfab-docs"
source: "https://github.com/MicrosoftDocs/playfab-docs/blob/HEAD/playfab-docs/multiplayer/lobby/playfabmultiplayerreference-cpp/pflobby/structs/pflobbydisconnectedstatechange.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# PFLobbyDisconnectedStateChange  

Information specific to the *Disconnected* type of state change.  

## Syntax  
  
```cpp
struct PFLobbyDisconnectedStateChange : PFLobbyStateChange {  
    PFLobbyHandle lobby;  
}  
```
  
### Members  
  
**`lobby`** &nbsp; PFLobbyHandle  
*must not be null*  
  
The lobby that has disconnected.
  
## Remarks  
  
This state change signals that the lobby has completed disconnecting. This is the last state change that will be provided for this lobby object. Once this state change is returned to [PFMultiplayerFinishProcessingLobbyStateChanges()](../functions/pfmultiplayerfinishprocessinglobbystatechanges.md), the Lobby object memory will become invalid.
  
## Requirements  
  
**Header:** PFLobby.h
  
## See also  
[PFLobby members](../pflobby_members.md)  

  
  
