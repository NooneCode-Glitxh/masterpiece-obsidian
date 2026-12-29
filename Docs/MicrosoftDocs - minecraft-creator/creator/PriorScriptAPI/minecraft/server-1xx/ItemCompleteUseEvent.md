---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/PriorScriptAPI/minecraft/server-1xx/ItemCompleteUseEvent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# ItemCompleteUseEvent Class (Version 1.x.x)

> [!IMPORTANT]
> This documentation is for an older version of this module. Go to the latest documentation [*here*](../../../scriptapi/minecraft/server/ItemCompleteUseEvent.md).

## Classes that extend ItemCompleteUseEvent
- [*ItemComponentCompleteUseEvent*](ItemComponentCompleteUseEvent.md)

Contains information related to a chargeable item completing being charged.

## Properties

### **itemStack**
`read-only itemStack: ItemStack;`

Returns the item stack that has completed charging.

Type: [*ItemStack*](ItemStack.md)

### **source**
`read-only source: Player;`

Returns the source entity that triggered this item event.

Type: [*Player*](Player.md)
