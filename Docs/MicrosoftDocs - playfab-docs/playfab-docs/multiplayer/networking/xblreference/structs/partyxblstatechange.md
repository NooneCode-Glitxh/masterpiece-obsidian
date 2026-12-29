---
type: guide
from: "MicrosoftDocs/playfab-docs"
source: "https://github.com/MicrosoftDocs/playfab-docs/blob/HEAD/playfab-docs/multiplayer/networking/xblreference/structs/partyxblstatechange.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# PartyXblStateChange  

A generic, base structure representation of an event or change in state in the Party Xbox Live Helper library.  

## Syntax  
  
```cpp
struct PartyXblStateChange {  
    PartyXblStateChangeType stateChangeType;  
}  
```
  
### Members  
  
**`stateChangeType`** &nbsp; [PartyXblStateChangeType](../enums/partyxblstatechangetype.md)  
  
The specific type of the state change represented.
  
Use this field to determine which corresponding derived structure is represented by this PartyXblStateChange structure header.
  
## Remarks  
  
PartyXblStateChange structures are reported by [PartyXblManager::StartProcessingStateChanges()](../classes/PartyXblManager/methods/partyxblmanager_startprocessingstatechanges.md) for the title to handle and then promptly pass back via the [PartyXblManager::FinishProcessingStateChanges()](../classes/PartyXblManager/methods/partyxblmanager_finishprocessingstatechanges.md) method. <br /><br /> The ```stateChangeType``` field indicates which kind of state change occurred, and this base structure should then be cast to a more specific derived structure to retrieve additional event-specific information.
  
## Requirements  
  
**Header:** PartyXboxLive.h
  
## See also  
[PartyXboxLive members](../partyxboxlive_members.md)  
[PartyXblManager::StartProcessingStateChanges](../classes/PartyXblManager/methods/partyxblmanager_startprocessingstatechanges.md)  
[PartyXblManager::FinishProcessingStateChanges](../classes/PartyXblManager/methods/partyxblmanager_finishprocessingstatechanges.md)
  
  
