---
type: guide
from: "MicrosoftDocs/playfab-docs"
source: "https://github.com/MicrosoftDocs/playfab-docs/blob/HEAD/playfab-docs/multiplayer/lobby/playfabmultiplayerreference-cpp/pfmatchmaking/enums/pfmultiplayerprotocoltype.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# PFMultiplayerProtocolType  

The protocol type used for connecting to a PlayFab Multiplayer Server port.    

## Syntax  
  
```cpp
enum class PFMultiplayerProtocolType  : uint32_t  
{  
    Tcp = 0,  
    Udp = 1,  
}  
```  
  
## Constants  
  
| Constant | Description |
| --- | --- |
| Tcp | Transmission Control Protocol |  
| Udp | User Datagram Protocol |  
  
  
## Requirements  
  
**Header:** PFMatchmaking.h
  
## See also  
[PFMatchmaking members](../pfmatchmaking_members.md)  

  
  
