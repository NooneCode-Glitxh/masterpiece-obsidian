---
type: guide
from: "MicrosoftDocs/playfab-docs"
source: "https://github.com/MicrosoftDocs/playfab-docs/blob/HEAD/playfab-docs/multiplayer/lobby/playfabmultiplayerreference-cpp/pfmatchmaking/structs/pfmatchmakingticketcompletedstatechange.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# PFMatchmakingTicketCompletedStateChange  

Information specific to the *TicketCompleted* type of state change.  

## Syntax  
  
```cpp
struct PFMatchmakingTicketCompletedStateChange : PFMatchmakingStateChange {  
    HRESULT result;  
    PFMatchmakingTicketHandle ticket;  
    void* asyncContext;  
}  
```
  
### Members  
  
**`result`** &nbsp; HRESULT  
  
An error code indicating whether the ticket succeeded or, if it failed, why it failed.
  
**`ticket`** &nbsp; PFMatchmakingTicketHandle  
*must not be null*  
  
The matchmaking ticket that completed.
  
**`asyncContext`** &nbsp; void*  
  
The async context provided to the call associated with this state change.
  
  
## Requirements  
  
**Header:** PFMatchmaking.h
  
## See also  
[PFMatchmaking members](../pfmatchmaking_members.md)  

  
  
