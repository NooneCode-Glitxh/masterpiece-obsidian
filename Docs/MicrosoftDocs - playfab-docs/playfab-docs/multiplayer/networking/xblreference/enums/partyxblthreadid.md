---
type: guide
from: "MicrosoftDocs/playfab-docs"
source: "https://github.com/MicrosoftDocs/playfab-docs/blob/HEAD/playfab-docs/multiplayer/networking/xblreference/enums/partyxblthreadid.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# PartyXblThreadId  

Threads that Party Xbox Live Helper library uses for internal purposes.    

## Syntax  
  
```cpp
enum class PartyXblThreadId    
{  
    WebRequest = 0,  
}  
```  
  
## Constants  
  
| Constant | Description |
| --- | --- |
| WebRequest | Represents the Party Xbox Live Helper library internal web request threads.<br/><br/> The internal networking thread is driven from both network I/O and polling mechanisms. It wakes every 50 to 100 milliseconds or whenever network traffic is received. |  
  
  
## Requirements  
  
**Header:** PartyXboxLive.h
  
## See also  
[PartyXboxLive members](../partyxboxlive_members.md)  
[PartyXblManager::GetThreadAffinityMask](../classes/PartyXblManager/methods/partyxblmanager_getthreadaffinitymask.md)  
[PartyXblManager::SetThreadAffinityMask](../classes/PartyXblManager/methods/partyxblmanager_setthreadaffinitymask.md)
  
  
