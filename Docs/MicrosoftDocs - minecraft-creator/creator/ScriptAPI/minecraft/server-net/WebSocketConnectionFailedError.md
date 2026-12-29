---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-net/WebSocketConnectionFailedError.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# WebSocketConnectionFailedError Class

## Extends
- *Error*

An error thrown when the connection with the WebSocket server has failed.

## Properties

### **errorCode**
`read-only errorCode: HttpStatusCode;`

The error code received when attempting to connect with the server.

Type: [*HttpStatusCode*](HttpStatusCode.md)

Notes:
  - This property can be read in early-execution mode.

### **uri**
`read-only uri: string;`

The URI provided to make this connection attempt that failed.

Type: *string*

Notes:
  - This property can be read in early-execution mode.
