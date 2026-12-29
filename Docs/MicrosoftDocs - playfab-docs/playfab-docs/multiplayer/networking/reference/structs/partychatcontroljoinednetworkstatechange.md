---
type: guide
from: "MicrosoftDocs/playfab-docs"
source: "https://github.com/MicrosoftDocs/playfab-docs/blob/HEAD/playfab-docs/multiplayer/networking/reference/structs/partychatcontroljoinednetworkstatechange.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# PartyChatControlJoinedNetworkStateChange  

Information specific to the *ChatControlJoinedNetwork* type of state change.  

## Syntax  
  
```cpp
struct PartyChatControlJoinedNetworkStateChange : PartyStateChange {  
    PartyNetwork* network;  
    PartyChatControl* chatControl;  
}  
```
  
### Members  
  
**`network`** &nbsp; [PartyNetwork](../classes/PartyNetwork/partynetwork.md)*  
  
The network joined.
  
**`chatControl`** &nbsp; [PartyChatControl](../classes/PartyChatControl/partychatcontrol.md)*  
  
The chat control that joined the network.
  
  
## Requirements  
  
**Header:** Party.h
  
## See also  
[Party members](../party_members.md)  
[PartyNetwork::ConnectChatControl](../classes/PartyNetwork/methods/partynetwork_connectchatcontrol.md)
  
  
