---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/ItemComponentConsumeEvent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# ItemComponentConsumeEvent Class

Contains information related to a food item being consumed.

## Properties

### **itemStack**
`read-only itemStack: ItemStack;`

The item stack that was consumed.

Type: [*ItemStack*](ItemStack.md)

### **source**
`read-only source: Entity;`

The source entity that consumed the item.

Type: [*Entity*](Entity.md)
