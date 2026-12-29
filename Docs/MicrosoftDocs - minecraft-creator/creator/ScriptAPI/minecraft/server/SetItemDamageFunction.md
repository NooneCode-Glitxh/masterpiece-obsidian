---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/SetItemDamageFunction.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# SetItemDamageFunction Class

## Extends
- [*LootItemFunction*](LootItemFunction.md)

Loot item function that modifies the durability value of the item dropped.

## Properties

### **damage**
`read-only damage: minecraftcommon.NumberRange;`

The value range from which the function randomly chooses the durability value to assign. Contains minimum and maximum values. Must always be between 0.0 and 1.0.

Type: [*@minecraft/common.NumberRange*](../../../scriptapi/minecraft/common/NumberRange.md)
