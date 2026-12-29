---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/PriorScriptAPI/minecraft/server-1xx/ItemCustomComponent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# ItemCustomComponent Interface (Version 1.x.x)

> [!IMPORTANT]
> This documentation is for an older version of this module. Go to the latest documentation [*here*](../../../scriptapi/minecraft/server/ItemCustomComponent.md).

Contains a set of events that will be raised for an item. This object must be bound using the ItemComponentRegistry.

## Properties

### **onBeforeDurabilityDamage**
`onBeforeDurabilityDamage?: (arg0: ItemComponentBeforeDurabilityDamageEvent) => void;`

This function will be called when an item containing this component is hitting an entity and about to take durability damage.

Type: (arg0: [*ItemComponentBeforeDurabilityDamageEvent*](ItemComponentBeforeDurabilityDamageEvent.md)) => *void*

### **onCompleteUse**
`onCompleteUse?: (arg0: ItemComponentCompleteUseEvent) => void;`

This function will be called when an item containing this component's use duration was completed.

Type: (arg0: [*ItemComponentCompleteUseEvent*](ItemComponentCompleteUseEvent.md)) => *void*

### **onConsume**
`onConsume?: (arg0: ItemComponentConsumeEvent) => void;`

This function will be called when an item containing this component is eaten by an entity.

Type: (arg0: [*ItemComponentConsumeEvent*](ItemComponentConsumeEvent.md)) => *void*

### **onHitEntity**
`onHitEntity?: (arg0: ItemComponentHitEntityEvent) => void;`

This function will be called when an item containing this component is used to hit another entity.

Type: (arg0: [*ItemComponentHitEntityEvent*](ItemComponentHitEntityEvent.md)) => *void*

### **onMineBlock**
`onMineBlock?: (arg0: ItemComponentMineBlockEvent) => void;`

This function will be called when an item containing this component is used to mine a block.

Type: (arg0: [*ItemComponentMineBlockEvent*](ItemComponentMineBlockEvent.md)) => *void*

### **onUse**
`onUse?: (arg0: ItemComponentUseEvent) => void;`

This function will be called when an item containing this component is used by a player.

Type: (arg0: [*ItemComponentUseEvent*](ItemComponentUseEvent.md)) => *void*

### **onUseOn**
`onUseOn?: (arg0: ItemComponentUseOnEvent) => void;`

This function will be called when an item containing this component is used on a block.

Type: (arg0: [*ItemComponentUseOnEvent*](ItemComponentUseOnEvent.md)) => *void*
