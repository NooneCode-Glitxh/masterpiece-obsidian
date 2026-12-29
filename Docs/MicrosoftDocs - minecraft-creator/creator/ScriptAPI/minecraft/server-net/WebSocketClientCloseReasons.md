---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-net/WebSocketClientCloseReasons.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# WebSocketClientCloseReasons Enumeration

## Constants
### **ClosedByServer**
`ClosedByServer = 0`

The server has closed the socket.
### **ClosedByClient**
`ClosedByClient = 1`

The client has closed the socket.
### **IncomingPayloadsTooLarge**
`IncomingPayloadsTooLarge = 2`

The client has received payloads whose body exceeds the configured maximum size allowed per tick so the client has closed the socket.
