---
type: guide
from: "MicrosoftDocs/playfab-docs"
source: "https://github.com/MicrosoftDocs/playfab-docs/blob/HEAD/playfab-docs/multiplayer/lobby/playfabmultiplayerreference-cpp/pfmultiplayer/enums/pfmultiplayerthreadid.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# PFMultiplayerThreadId  

Threads that Multiplayer library uses for internal purposes.    

## Syntax  
  
```cpp
enum class PFMultiplayerThreadId  : uint32_t  
{  
    Networking = 0,  
}  
```  
  
## Constants  
  
| Constant | Description |
| --- | --- |
| Networking | Represents Multiplayer library internal networking threads |  
  
  
## Requirements  
  
**Header:** PFMultiplayer.h
  
## See also  
[PFMultiplayer members](../pfmultiplayer_members.md)  
[PFMultiplayerSetThreadAffinityMask](../functions/pfmultiplayersetthreadaffinitymask.md)
  
  
