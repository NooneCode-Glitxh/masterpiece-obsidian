---
type: guide
from: "MicrosoftDocs/playfab-docs"
source: "https://github.com/MicrosoftDocs/playfab-docs/blob/HEAD/playfab-docs/multiplayer/networking/reference/classes/PartyAudioManipulationSourceStream/methods/partyaudiomanipulationsourcestream_getconfiguration.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# PartyAudioManipulationSourceStream::GetConfiguration  

Retrieves the source stream configuration.  

## Syntax  
  
```cpp
PartyError GetConfiguration(  
    PartyAudioManipulationSourceStreamConfiguration* configuration  
)  
```  
  
### Parameters  
  
**`configuration`** &nbsp; [PartyAudioManipulationSourceStreamConfiguration*](../../../structs/partyaudiomanipulationsourcestreamconfiguration.md)  
*output*  
  
The stream configuration.  
  
  
### Return value  
PartyError
  
```c_partyErrorSuccess``` if the call succeeded or an error code otherwise. The human-readable form of the error code can be retrieved via [PartyManager::GetErrorMessage()](../../PartyManager/methods/partymanager_geterrormessage.md).
  
## Remarks  
  
The stream configuration matches the configuration provided to the call to [PartyChatControl::ConfigureAudioManipulationVoiceStream()](../../PartyChatControl/methods/partychatcontrol_configureaudiomanipulationvoicestream.md) used to create this stream.
  
## Requirements  
  
**Header:** Party.h
  
## See also  
[PartyAudioManipulationSourceStream](../partyaudiomanipulationsourcestream.md)  
[PartyChatControl::ConfigureAudioManipulationVoiceStream](../../PartyChatControl/methods/partychatcontrol_configureaudiomanipulationvoicestream.md)
  
  
