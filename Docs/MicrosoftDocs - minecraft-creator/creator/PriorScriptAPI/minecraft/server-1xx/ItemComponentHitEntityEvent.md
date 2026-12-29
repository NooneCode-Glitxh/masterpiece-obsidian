---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/PriorScriptAPI/minecraft/server-1xx/ItemComponentHitEntityEvent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# ItemComponentHitEntityEvent Class (Version 1.x.x)

> [!IMPORTANT]
> This documentation is for an older version of this module. Go to the latest documentation [*here*](../../../scriptapi/minecraft/server/ItemComponentHitEntityEvent.md).

Contains information regarding when an item is used to hit an entity.

## Properties

### **attackingEntity**
`read-only attackingEntity: Entity;`

The attacking entity.

Type: [*Entity*](Entity.md)

### **hadEffect**
`read-only hadEffect: boolean;`

Whether the hit landed or had any effect.

Type: *boolean*

### **hitEntity**
`read-only hitEntity: Entity;`

The entity being hit.

Type: [*Entity*](Entity.md)

### **itemStack**
`read-only itemStack?: ItemStack;`

The item stack used to hit the entity.

Type: [*ItemStack*](ItemStack.md)
