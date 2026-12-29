---
type: guide
from: "MicrosoftDocs/playfab-docs"
source: "https://github.com/MicrosoftDocs/playfab-docs/blob/HEAD/playfab-docs/multiplayer/networking/reference/classes/PartyManager/methods/partymanager_getoption.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# PartyManager::GetOption  

Retrieves an option used to fine-tune Party library functionality.  

## Syntax  
  
```cpp
PartyError GetOption(  
    const void* object,  
    PartyOption option,  
    void* value  
)  
```  
  
### Parameters  
  
**`object`** &nbsp; void*  
*optional*  
  
The Party library object that may be required as context for different [PartyOption](../../../enums/partyoption.md) values.  
  
**`option`** &nbsp; [PartyOption](../../../enums/partyoption.md)  
  
The Party library option to retrieve.  
  
**`value`** &nbsp; void*  
*output*  
  
An output value to fill with the current `option` setting. If this option has not yet been overridden by a call to [PartyManager::SetOption()](partymanager_setoption.md), this method will retrieve that option's default value.  
  
  
### Return value  
PartyError
  
```c_partyErrorSuccess``` if the call succeeded or an error code otherwise.
  
  
## Requirements  
  
**Header:** Party.h
  
## See also  
[PartyManager](../partymanager.md)  
[PartyOption](../../../enums/partyoption.md)  
[PartyManager::SetOption](partymanager_setoption.md)
  
  
