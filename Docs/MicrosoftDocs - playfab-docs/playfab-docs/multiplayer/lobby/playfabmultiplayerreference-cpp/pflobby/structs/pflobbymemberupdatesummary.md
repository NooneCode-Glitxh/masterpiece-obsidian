---
type: guide
from: "MicrosoftDocs/playfab-docs"
source: "https://github.com/MicrosoftDocs/playfab-docs/blob/HEAD/playfab-docs/multiplayer/lobby/playfabmultiplayerreference-cpp/pflobby/structs/pflobbymemberupdatesummary.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# PFLobbyMemberUpdateSummary  

A collection of hints about an update which has been successfully applied to the lobby on behalf of a member.  

## Syntax  
  
```cpp
struct PFLobbyMemberUpdateSummary {  
    PFEntityKey member;  
    bool connectionStatusUpdated;  
    uint32_t updatedMemberPropertyCount;  
    const char* const* updatedMemberPropertyKeys;  
}  
```
  
### Members  
  
**`member`** &nbsp; [PFEntityKey](../../pfmultiplayer/pfentitykey_clientsdk.md)  
  
The member which performed the update
  
**`connectionStatusUpdated`** &nbsp; bool  
  
A flag indicating whether the member's connection status has updated.
  
**`updatedMemberPropertyCount`** &nbsp; uint32_t  
  
The number of member properties which have been updated for ```member```.
  
**`updatedMemberPropertyKeys`** &nbsp; const char* const*  
*array of size `updatedMemberPropertyCount`*  
  
The keys of the member properties which have been updated for ```member```.
  
  
## Requirements  
  
**Header:** PFLobby.h
  
## See also  
[PFLobby members](../pflobby_members.md)  

  
  
