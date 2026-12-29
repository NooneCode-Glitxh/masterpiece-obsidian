---
type: guide
from: "MicrosoftDocs/playfab-docs"
source: "https://github.com/MicrosoftDocs/playfab-docs/blob/HEAD/playfab-docs/multiplayer/networking/reference/structs/partynetworkconfigurationmadeavailablestatechange.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# PartyNetworkConfigurationMadeAvailableStateChange  

Information specific to the *NetworkConfigurationMadeAvailable* type of state change.  

## Syntax  
  
```cpp
struct PartyNetworkConfigurationMadeAvailableStateChange : PartyStateChange {  
    PartyNetwork* network;  
    PartyNetworkConfiguration* networkConfiguration;  
}  
```
  
### Members  
  
**`network`** &nbsp; [PartyNetwork](../classes/PartyNetwork/partynetwork.md)*  
  
The network where the network configuration was made available.
  
**`networkConfiguration`** &nbsp; [PartyNetworkConfiguration](partynetworkconfiguration.md)*  
  
The newly available network configuration.
  
  
## Requirements  
  
**Header:** Party.h
  
## See also  
[Party members](../party_members.md)  
[PartyNetwork::GetNetworkConfiguration](../classes/PartyNetwork/methods/partynetwork_getnetworkconfiguration.md)
  
  
