---
type: guide
from: "MicrosoftDocs/playfab-docs"
source: "https://github.com/MicrosoftDocs/playfab-docs/blob/HEAD/playfab-docs/multiplayer/networking/reference/structs/partyregion.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# PartyRegion  

Represents a Party library region.  

## Syntax  
  
```cpp
struct PartyRegion {  
    char regionName[c_maxRegionNameStringLength + 1];  
    uint32_t roundTripLatencyInMilliseconds;  
}  
```
  
### Members  
  
**`regionName`** &nbsp; char[c_maxRegionNameStringLength + 1]  
  
The name of the Azure region, such as "eastus2".
  
This name is not localized to the current user's language, and showing the string directly in UI is not recommended outside of troubleshooting.
  
**`roundTripLatencyInMilliseconds`** &nbsp; uint32_t  
  
The round trip latency between the local device and the region's datacenter.
  
  
## Requirements  
  
**Header:** Party.h
  
## See also  
[Party members](../party_members.md)  

  
  
