---
type: guide
from: "MicrosoftDocs/playfab-docs"
source: "https://github.com/MicrosoftDocs/playfab-docs/blob/HEAD/playfab-docs/multiplayer/networking/reference/structs/partymutabledatabuffer.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# PartyMutableDataBuffer  

A data buffer that can be modified by the app.  

## Syntax  
  
```cpp
struct PartyMutableDataBuffer {  
    void* buffer;  
    uint32_t bufferByteCount;  
}  
```
  
### Members  
  
**`buffer`** &nbsp; void*  
*buffer of size `bufferByteCount` bytes*  
  
The data buffer.
  
**`bufferByteCount`** &nbsp; uint32_t  
  
The size of the buffer in bytes.
  
  
## Requirements  
  
**Header:** Party.h
  
## See also  
[Party members](../party_members.md)  

  
  
