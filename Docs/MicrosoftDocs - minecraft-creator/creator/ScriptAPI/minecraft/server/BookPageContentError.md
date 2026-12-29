---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/BookPageContentError.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# BookPageContentError Class

## Extends
- *Error*

The error called if page content being set on an [*@minecraft/server.ItemBookComponent*](../../../scriptapi/minecraft/server/ItemBookComponent.md) are invalid ie. exceeding the maximum page length.

## Properties

### **pageIndex**
`read-only pageIndex: number;`

The index of the page requested to be modified.

Type: *number*

Notes:
  - This property can be read in early-execution mode.

### **reason**
`read-only reason: BookErrorReason;`

The reason for the error.

Type: [*BookErrorReason*](BookErrorReason.md)

Notes:
  - This property can be read in early-execution mode.
