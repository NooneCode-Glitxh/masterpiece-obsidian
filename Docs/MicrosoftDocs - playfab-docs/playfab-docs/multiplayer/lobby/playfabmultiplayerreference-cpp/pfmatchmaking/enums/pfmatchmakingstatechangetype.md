---
type: guide
from: "MicrosoftDocs/playfab-docs"
source: "https://github.com/MicrosoftDocs/playfab-docs/blob/HEAD/playfab-docs/multiplayer/lobby/playfabmultiplayerreference-cpp/pfmatchmaking/enums/pfmatchmakingstatechangetype.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# PFMatchmakingStateChangeType  

The types of state changes that can occur in the Matchmaking library.    

## Syntax  
  
```cpp
enum class PFMatchmakingStateChangeType  : uint32_t  
{  
    TicketStatusChanged = 0,  
    TicketCompleted = 1,  
}  
```  
  
## Constants  
  
| Constant | Description |
| --- | --- |
| TicketStatusChanged | A matchmaking ticket status has changed.<br/><br/> The PFMatchmakingStateChange object should be cast to a [PFMatchmakingTicketStatusChangedStateChange](../structs/pfmatchmakingticketstatuschangedstatechange.md) object for more information. |  
| TicketCompleted | A matchmaking ticket has completed.<br/><br/> The PFMatchmakingStateChange object should be cast to a [PFMatchmakingTicketCompletedStateChange](../structs/pfmatchmakingticketcompletedstatechange.md) object for more information. |  
  
  
## Requirements  
  
**Header:** PFMatchmaking.h
  
## See also  
[PFMatchmaking members](../pfmatchmaking_members.md)  

  
  
