---
type: guide
from: "MicrosoftDocs/playfab-docs"
source: "https://github.com/MicrosoftDocs/playfab-docs/blob/HEAD/playfab-docs/multiplayer/networking/reference/classes/PartyAudioManipulationSourceStream/methods/partyaudiomanipulationsourcestream_returnbuffer.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# PartyAudioManipulationSourceStream::ReturnBuffer  

Tells the library it can reclaim memory associated with this buffer.  

## Syntax  
  
```cpp
PartyError ReturnBuffer(  
    void* buffer  
)  
```  
  
### Parameters  
  
**`buffer`** &nbsp; void*  
*input not valid afterwards*  
  
The buffer to return, which is the *buffer* field of a PartyDataBuffer previously retrieved from this source stream [PartyAudioManipulationSourceStream::GetNextBuffer()](partyaudiomanipulationsourcestream_getnextbuffer.md).  
  
  
### Return value  
PartyError
  
```c_partyErrorSuccess``` if the call succeeded or an error code otherwise. The human-readable form of the error code can be retrieved via [PartyManager::GetErrorMessage()](../../PartyManager/methods/partymanager_geterrormessage.md).
  
  
## Requirements  
  
**Header:** Party.h
  
## See also  
[PartyAudioManipulationSourceStream](../partyaudiomanipulationsourcestream.md)  
[PartyAudioManipulationSourceStream::GetNextBuffer](partyaudiomanipulationsourcestream_getnextbuffer.md)
  
  
