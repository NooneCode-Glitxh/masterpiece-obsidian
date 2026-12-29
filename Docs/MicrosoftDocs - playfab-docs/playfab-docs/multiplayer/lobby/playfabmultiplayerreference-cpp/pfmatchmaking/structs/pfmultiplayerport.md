---
type: guide
from: "MicrosoftDocs/playfab-docs"
source: "https://github.com/MicrosoftDocs/playfab-docs/blob/HEAD/playfab-docs/multiplayer/lobby/playfabmultiplayerreference-cpp/pfmatchmaking/structs/pfmultiplayerport.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# PFMultiplayerPort  

A port used by a Playfab Multiplayer Server.  

## Syntax  
  
```cpp
struct PFMultiplayerPort {  
    const char* name;  
    uint32_t num;  
    PFMultiplayerProtocolType protocol;  
}  
```
  
### Members  
  
**`name`** &nbsp; const char*  
*is null-terminated*  
  
The name of the port as specified in the PlayFab Game Manager server settings.
  
**`num`** &nbsp; uint32_t  
  
The number for the port.
  
**`protocol`** &nbsp; [PFMultiplayerProtocolType](../enums/pfmultiplayerprotocoltype.md)  
  
The protocol for the port.
  
  
## Requirements  
  
**Header:** PFMatchmaking.h
  
## See also  
[PFMatchmaking members](../pfmatchmaking_members.md)  

  
  
