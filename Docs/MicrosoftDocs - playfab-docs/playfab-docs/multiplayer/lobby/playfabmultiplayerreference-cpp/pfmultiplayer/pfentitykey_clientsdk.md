---
type: guide
from: "MicrosoftDocs/playfab-docs"
source: "https://github.com/MicrosoftDocs/playfab-docs/blob/HEAD/playfab-docs/multiplayer/lobby/playfabmultiplayerreference-cpp/pfmultiplayer/pfentitykey_clientsdk.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# PFEntityKey  

PFEntityKey data model. Combined entity type and ID structure which uniquely identifies a single entity.  

## Syntax  
  
```cpp
typedef struct PFEntityKey {  
    const char* id;  
    const char* type;  
} PFEntityKey;  
```
  
### Members  
  
**`id`** &nbsp; const char*  
*_Null_terminated_*  
  
Unique ID of the entity.
  
**`type`** &nbsp; const char*  
*_Null_terminated_*  
  
Entity type. See https://docs.microsoft.com/gaming/playfab/features/data/entities/available-built-in-entity-types.
  
Player entities are typically the ```title_player_account``` type. For more information, see https://docs.microsoft.com/gaming/playfab/features/data/entities/available-built-in-entity-types.
  
## Remarks  
  
For more information about entities, see https://docs.microsoft.com/gaming/playfab/features/data/entities/.
  
## Requirements  
  
**Header:** PFEntityKey.h

  
  
