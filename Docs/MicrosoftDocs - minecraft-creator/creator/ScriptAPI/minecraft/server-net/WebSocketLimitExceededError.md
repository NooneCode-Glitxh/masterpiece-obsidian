---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-net/WebSocketLimitExceededError.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# WebSocketLimitExceededError Class

## Extends
- *Error*

An error that is thrown when the maximum number of connected WebSockets is reached.

## Properties

### **connectedSockets**
`read-only connectedSockets: number;`

Number of WebSocket connections already active when rejected.

Type: *number*

Notes:
  - This property can be read in early-execution mode.

### **maxConcurrentConnections**
`read-only maxConcurrentConnections: number;`

Configured maximum active WebSocket connections.

Type: *number*

Notes:
  - This property can be read in early-execution mode.
