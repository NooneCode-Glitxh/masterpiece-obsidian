---
type: guide
from: "MicrosoftDocs/playfab-docs"
source: "https://github.com/MicrosoftDocs/playfab-docs/blob/HEAD/playfab-docs/multiplayer/networking/reference/structs/partyprofilingmethodentranceeventdata.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# PartyProfilingMethodEntranceEventData  

Information specific to the *MethodEntrance* type of profiling event.  

## Syntax  
  
```cpp
struct PartyProfilingMethodEntranceEventData {  
    PartyString methodName;  
}  
```
  
### Members  
  
**`methodName`** &nbsp; [PartyString](../typedefs.md)  
  
A string containing the fully qualified name of the method responsible for the callback.
  
  
## Requirements  
  
**Header:** Party.h
  
## See also  
[Party members](../party_members.md)  
[PartyProfilingMethodEntranceCallback](../callbacks/partyprofilingmethodentrancecallback.md)
  
  
