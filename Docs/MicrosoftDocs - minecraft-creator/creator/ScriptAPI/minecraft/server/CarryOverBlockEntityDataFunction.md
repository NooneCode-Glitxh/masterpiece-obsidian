---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/CarryOverBlockEntityDataFunction.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# CarryOverBlockEntityDataFunction Class

> [!CAUTION]
> This class is still in pre-release.  Its signature may change or it may be removed in future releases.

## Extends
- [*LootItemFunction*](LootItemFunction.md)

Loot item function that will try to copy the block entity data from the destroyed block to the dropped item.

## Properties

### **dynamicProperties**
`read-only dynamicProperties: boolean;`

If true, and if the block entity had dynamic_properties, the function will copy the dynamic properties from the block entity to the dropped item.

Type: *boolean*

### **entityStorage**
`read-only entityStorage: boolean;`

If true, and if the block entity supports entity storage, the function will copy the stored entities from the block entity to the dropped item without releasing them. Placing the item restores the stored entities if the placed block supports entity storage. In loot table JSON, the optional entity_storage Boolean field defaults to false and is independent of dynamic_properties. Requires the Upcoming Creator Features experiment.

Type: *boolean*
