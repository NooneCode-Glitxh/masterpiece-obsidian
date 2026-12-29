---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/EnchantWithLevelsFunction.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# EnchantWithLevelsFunction Class

## Extends
- [*LootItemFunction*](LootItemFunction.md)

Loot item function that applies a random enchant to the dropped item.

## Properties

### **levels**
`read-only levels: minecraftcommon.NumberRange;`

The value range from which the function randomly chooses the level of enchantment to apply. Contains minimum and maximum values.

Type: [*@minecraft/common.NumberRange*](../../../scriptapi/minecraft/common/NumberRange.md)

### **treasure**
`read-only treasure: boolean;`

Value that determines whether or not treasure enchants should be included in the random enchant selection.

Type: *boolean*
