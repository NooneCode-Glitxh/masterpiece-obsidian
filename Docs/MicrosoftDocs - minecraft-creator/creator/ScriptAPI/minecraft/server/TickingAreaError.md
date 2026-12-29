---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/TickingAreaError.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# TickingAreaError Class

## Extends
- *Error*

The error returned from invalid [*@minecraft/server.TickingAreaManager*](../../../scriptapi/minecraft/server/TickingAreaManager.md) method calls.

## Properties

### **reason**
`read-only reason: TickingAreaErrorReason;`

The specific reason that the error was thrown.

Type: [*TickingAreaErrorReason*](TickingAreaErrorReason.md)

Notes:
  - This property can be read in early-execution mode.
