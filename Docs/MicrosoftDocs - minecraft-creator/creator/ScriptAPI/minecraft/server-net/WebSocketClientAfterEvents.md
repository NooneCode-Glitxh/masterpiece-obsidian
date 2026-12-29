---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-net/WebSocketClientAfterEvents.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# WebSocketClientAfterEvents Class

## Properties

### **close**
`read-only close: CloseAfterEventSignal;`

Type: [*CloseAfterEventSignal*](CloseAfterEventSignal.md)

Notes:
  - This property can be read in early-execution mode.

### **message**
`read-only message: MessageAfterEventSignal;`

Type: [*MessageAfterEventSignal*](MessageAfterEventSignal.md)

Notes:
  - This property can be read in early-execution mode.
