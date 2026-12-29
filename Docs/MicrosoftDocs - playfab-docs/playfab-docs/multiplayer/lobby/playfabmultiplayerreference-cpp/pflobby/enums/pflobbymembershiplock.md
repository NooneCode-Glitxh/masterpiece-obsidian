---
type: guide
from: "MicrosoftDocs/playfab-docs"
source: "https://github.com/MicrosoftDocs/playfab-docs/blob/HEAD/playfab-docs/multiplayer/lobby/playfabmultiplayerreference-cpp/pflobby/enums/pflobbymembershiplock.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# PFLobbyMembershipLock  

Values representing the state of the lobby's membership lock.    

## Syntax  
  
```cpp
enum class PFLobbyMembershipLock  : uint32_t  
{  
    Unlocked = 0,  
    Locked = 1,  
}  
```  
  
## Constants  
  
| Constant | Description |
| --- | --- |
| Unlocked | Lobby membership is unlocked. New members will not be prevented from joining. |  
| Locked | Lobby membership is locked. New members will be prevented from joining. |  
  
  
## Requirements  
  
**Header:** PFLobby.h
  
## See also  
[PFLobby members](../pflobby_members.md)  

  
  
