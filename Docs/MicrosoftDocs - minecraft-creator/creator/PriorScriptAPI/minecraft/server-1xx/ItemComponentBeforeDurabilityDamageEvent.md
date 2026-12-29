---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/PriorScriptAPI/minecraft/server-1xx/ItemComponentBeforeDurabilityDamageEvent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# ItemComponentBeforeDurabilityDamageEvent Class (Version 1.x.x)

> [!IMPORTANT]
> This documentation is for an older version of this module. Go to the latest documentation [*here*](../../../scriptapi/minecraft/server/ItemComponentBeforeDurabilityDamageEvent.md).

Contains information regarding an item before it is damaged from hitting an entity.

## Properties

### **attackingEntity**
`read-only attackingEntity: Entity;`

The attacking entity.

Type: [*Entity*](Entity.md)

### **durabilityDamage**
`durabilityDamage: number;`

The damage applied to the item's durability when the event occurs.

Type: *number*

### **hitEntity**
`read-only hitEntity: Entity;`

The entity being hit.

Type: [*Entity*](Entity.md)

### **itemStack**
`itemStack?: ItemStack;`

The item stack used to hit the entity.

Type: [*ItemStack*](ItemStack.md)
