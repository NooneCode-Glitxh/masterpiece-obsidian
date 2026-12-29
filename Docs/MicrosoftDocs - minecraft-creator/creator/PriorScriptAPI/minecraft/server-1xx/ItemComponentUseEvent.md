---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/PriorScriptAPI/minecraft/server-1xx/ItemComponentUseEvent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# ItemComponentUseEvent Class (Version 1.x.x)

> [!IMPORTANT]
> This documentation is for an older version of this module. Go to the latest documentation [*here*](../../../scriptapi/minecraft/server/ItemComponentUseEvent.md).

Contains information regarding the use of an item.

## Properties

### **itemStack**
`read-only itemStack?: ItemStack;`

The item stack when the item was used.

Type: [*ItemStack*](ItemStack.md)

### **source**
`read-only source: Player;`

The player who used the item.

Type: [*Player*](Player.md)
