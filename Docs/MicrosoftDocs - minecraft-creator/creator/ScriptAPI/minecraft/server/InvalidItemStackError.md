---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/InvalidItemStackError.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# InvalidItemStackError Class

## Extends
- *Error*

The error called when an item is invalid. This can occur when accessing components on a removed item.

## Properties

### **itemType**
`read-only itemType: ItemType;`

The type of the item that is now invalid.

Type: [*ItemType*](ItemType.md)

Notes:
  - This property can be read in early-execution mode.
