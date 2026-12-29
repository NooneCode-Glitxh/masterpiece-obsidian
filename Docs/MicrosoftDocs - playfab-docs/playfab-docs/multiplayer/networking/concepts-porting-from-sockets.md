---
type: guide
from: "MicrosoftDocs/playfab-docs"
source: "https://github.com/MicrosoftDocs/playfab-docs/blob/HEAD/playfab-docs/multiplayer/networking/concepts-porting-from-sockets.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# Porting to PlayFab Party from Sockets

**TBD**


|Sockets call             |PlayFab Party equivalents                                                                                 |
|-------------------------|----------------------------------------------------------------------------------------------------------|
|`WSAStartup()` (Winsock)|`PartyManager::Initialize()`, `PartyManager::CreateLocalUser()`                                 |
|`socket()`              |`PartyManager::CreateNewNetwork()`, `PartyNetwork::ConnectToNetwork()`                          |
|`getsockaddr()`        |`PartyNetwork::GetNetworkDescriptor()`, `PartyManager::SerializeNetworkDescriptor`()          |
|`connect()`             |`PartyNetwork::ConnectToNetwork()` `PartyNetwork::CreateEndpoint()`                             |
|`send()`                |`PartyEndpoint::SendMessage()`                                                                        |
|`recv()`                |`PartyManager::StartProcessingStateChanges()`, `PartyManager::FinishProcessingStateChanges()`|
