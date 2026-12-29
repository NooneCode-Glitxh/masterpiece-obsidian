---
type: guide
from: "MicrosoftDocs/playfab-docs"
source: "https://github.com/MicrosoftDocs/playfab-docs/blob/HEAD/playfab-docs/multiplayer/lobby/playfabmultiplayerreference-cpp/pflobby/structs/pflobbyserverjoinconfiguration.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# PFLobbyServerJoinConfiguration  

The initial configuration data used when joining a client-owned lobby as a server.  

## Syntax  
  
```cpp
struct PFLobbyServerJoinConfiguration {  
    uint32_t serverPropertyCount;  
    const char* const* serverPropertyKeys;  
    const char* const* serverPropertyValues;  
}  
```
  
### Members  
  
**`serverPropertyCount`** &nbsp; uint32_t  
  
The number of initial properties for the server joining the lobby.
  
There may only be ```PFLobbyMaxServerPropertyCount``` concurrent properties at any given time.
  
**`serverPropertyKeys`** &nbsp; const char* const*  
*array of size `serverPropertyCount`*  
  
The keys of the initial properties for the server joining the lobby.
  
**`serverPropertyValues`** &nbsp; const char* const*  
*array of size `serverPropertyCount`*  
  
The values of the initial properties for the server joining the lobby.
  
  
## Requirements  
  
**Header:** PFLobby.h
  
## See also  
[PFLobby members](../pflobby_members.md)  

  
  
