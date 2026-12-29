---
type: guide
from: "MicrosoftDocs/playfab-docs"
source: "https://github.com/MicrosoftDocs/playfab-docs/blob/HEAD/playfab-docs/multiplayer/lobby/playfabmultiplayerreference-cpp/pflobby/structs/pflobbyinvitereceivedstatechange.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# PFLobbyInviteReceivedStateChange  

Information specific to the *InviteReceived* type of state change.  

## Syntax  
  
```cpp
struct PFLobbyInviteReceivedStateChange : PFLobbyStateChange {  
    PFEntityKey listeningEntity;  
    PFEntityKey invitingEntity;  
    const char* connectionString;  
    const char* lobbyId;  
}  
```
  
### Members  
  
**`listeningEntity`** &nbsp; [PFEntityKey](../../pfmultiplayer/pfentitykey_clientsdk.md)  
  
The entity which is listening for invites and which has been invited.
  
**`invitingEntity`** &nbsp; [PFEntityKey](../../pfmultiplayer/pfentitykey_clientsdk.md)  
  
The entity which has invited the ```listeningEntity``` to a lobby.
  
**`connectionString`** &nbsp; const char*  
*is null-terminated*  
  
The connection string of the lobby to which the ```listeningEntity``` has been invited.
  
**`lobbyId`** &nbsp; const char*  
*is null-terminated*  
  
The ID of the lobby to which the ```listeningEntity``` has been invited.
  
  
## Requirements  
  
**Header:** PFLobby.h
  
## See also  
[PFLobby members](../pflobby_members.md)  

  
  
