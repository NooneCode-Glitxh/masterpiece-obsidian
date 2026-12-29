---
type: guide
from: "MicrosoftDocs/playfab-docs"
source: "https://github.com/MicrosoftDocs/playfab-docs/blob/HEAD/playfab-docs/multiplayer/networking/xblreference/structs/partyxblhttpheader.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# PartyXblHttpHeader  

Information about an HTTP header.  

## Syntax  
  
```cpp
struct PartyXblHttpHeader {  
    PartyString name;  
    PartyString value;  
}  
```
  
### Members  
  
**`name`** &nbsp; [PartyString](../../reference/typedefs.md)  
  
The header's name.
  
**`value`** &nbsp; [PartyString](../../reference/typedefs.md)  
  
The header's value.
  
  
## Requirements  
  
**Header:** PartyXboxLive.h
  
## See also  
[PartyXboxLive members](../partyxboxlive_members.md)  

  
  
