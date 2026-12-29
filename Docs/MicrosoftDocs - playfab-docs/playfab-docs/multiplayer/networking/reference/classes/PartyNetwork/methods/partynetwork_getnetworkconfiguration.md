---
type: guide
from: "MicrosoftDocs/playfab-docs"
source: "https://github.com/MicrosoftDocs/playfab-docs/blob/HEAD/playfab-docs/multiplayer/networking/reference/classes/PartyNetwork/methods/partynetwork_getnetworkconfiguration.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# PartyNetwork::GetNetworkConfiguration  

Gets the network configuration which was set when creating the network.  

## Syntax  
  
```cpp
PartyError GetNetworkConfiguration(  
    const PartyNetworkConfiguration** networkConfiguration  
)  
```  
  
### Parameters  
  
**`networkConfiguration`** &nbsp; [PartyNetworkConfiguration**](../../../structs/partynetworkconfiguration.md)  
*library-allocated output*  
  
The output network configuration.  
  
  
### Return value  
PartyError
  
```c_partyErrorSuccess``` if the call succeeded or an error code otherwise. The human-readable form of the error code can be retrieved via [PartyManager::GetErrorMessage()](../../PartyManager/methods/partymanager_geterrormessage.md).
  
## Remarks  
  
This method returns an error until [PartyManager::StartProcessingStateChanges()](../../PartyManager/methods/partymanager_startprocessingstatechanges.md) provides a [PartyNetworkConfigurationMadeAvailableStateChange](../../../structs/partynetworkconfigurationmadeavailablestatechange.md).
  
## Requirements  
  
**Header:** Party.h
  
## See also  
[PartyNetwork](../partynetwork.md)  
[PartyNetworkConfigurationMadeAvailableStateChange](../../../structs/partynetworkconfigurationmadeavailablestatechange.md)
  
  
