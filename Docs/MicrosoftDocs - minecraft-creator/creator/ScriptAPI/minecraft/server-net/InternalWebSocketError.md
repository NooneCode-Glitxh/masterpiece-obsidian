---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-net/InternalWebSocketError.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# InternalWebSocketError Class

## Extends
- *Error*

An error thrown when a platform-level WebSocket error occurs.  Information provided in this class may be useful for diagnostics purposes but will differ from platform to platform.

## Properties

### **errorCode**
`read-only errorCode: number;`

Type: *number*

Notes:
  - This property can be read in early-execution mode.

### **errorMessage**
`read-only errorMessage: string;`

Type: *string*

Notes:
  - This property can be read in early-execution mode.
