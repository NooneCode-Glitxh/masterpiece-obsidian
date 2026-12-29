---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/ItemPotionComponent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# ItemPotionComponent Class

## Extends
- [*ItemComponent*](ItemComponent.md)

When present on an item, this item is a potion item.

## Properties

### **potionDeliveryType**
`read-only potionDeliveryType: PotionDeliveryType;`

The PotionDeliveryType associated with the potion item.

Type: [*PotionDeliveryType*](PotionDeliveryType.md)

Notes:
  - This property can throw errors when used.
    - Throws [*@minecraft/common.EngineError*](../../../scriptapi/minecraft/common/EngineError.md), *Error*

### **potionEffectType**
`read-only potionEffectType: PotionEffectType;`

The PotionEffectType associated with the potion item.

Type: [*PotionEffectType*](PotionEffectType.md)

Notes:
  - This property can throw errors when used.
    - Throws [*@minecraft/common.EngineError*](../../../scriptapi/minecraft/common/EngineError.md), *Error*

## Constants

### **componentId**
`static read-only componentId = "minecraft:potion";`

Type: *string*
