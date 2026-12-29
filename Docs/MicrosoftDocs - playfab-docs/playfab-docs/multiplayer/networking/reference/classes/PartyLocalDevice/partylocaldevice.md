---
type: guide
from: "MicrosoftDocs/playfab-docs"
source: "https://github.com/MicrosoftDocs/playfab-docs/blob/HEAD/playfab-docs/multiplayer/networking/reference/classes/PartyLocalDevice/partylocaldevice.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# PartyLocalDevice  

Represents the local device.  

## Syntax  
  
```cpp  
class PartyLocalDevice : public PartyDevice  
```  
  
## Public Methods  
  
| Name | Description |  
| --- | --- |  
| [CreateChatControl](methods/partylocaldevice_createchatcontrol.md) | Queues an asynchronous operation to create a local chat control for the specified user. |  
| [DestroyChatControl](methods/partylocaldevice_destroychatcontrol.md) | Queues an asynchronous operation to destroy a local chat control. |  

  
  
## Requirements  
  
**Header:** Party.h
  
## See also  
[Party members](../../party_members.md)  
[PartyDevice](../PartyDevice/partydevice.md)  
[PartyManager::GetLocalDevice](../PartyManager/methods/partymanager_getlocaldevice.md)
  
  
  
