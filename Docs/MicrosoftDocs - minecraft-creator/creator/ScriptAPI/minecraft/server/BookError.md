---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/BookError.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# BookError Class

## Extends
- *Error*

Errors that can be thrown when using [*@minecraft/server.ItemBookComponent*](../../../scriptapi/minecraft/server/ItemBookComponent.md).

## Properties

### **reason**
`read-only reason: BookErrorReason;`

The reason for the error.

Type: [*BookErrorReason*](BookErrorReason.md)

Notes:
  - This property can be read in early-execution mode.
