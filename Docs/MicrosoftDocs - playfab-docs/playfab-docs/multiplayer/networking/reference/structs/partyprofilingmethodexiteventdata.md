---
type: guide
from: "MicrosoftDocs/playfab-docs"
source: "https://github.com/MicrosoftDocs/playfab-docs/blob/HEAD/playfab-docs/multiplayer/networking/reference/structs/partyprofilingmethodexiteventdata.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# PartyProfilingMethodExitEventData  

Information specific to the *MethodExit* type of profiling event.  

## Syntax  
  
```cpp
struct PartyProfilingMethodExitEventData {  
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
[PartyProfilingMethodExitCallback](../callbacks/partyprofilingmethodexitcallback.md)
  
  
