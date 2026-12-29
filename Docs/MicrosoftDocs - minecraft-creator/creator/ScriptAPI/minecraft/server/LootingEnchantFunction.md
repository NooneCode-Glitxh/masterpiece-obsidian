---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/LootingEnchantFunction.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# LootingEnchantFunction Class

## Extends
- [*LootItemFunction*](LootItemFunction.md)

Loot item function that drops extra items if the provided tool has the looting enchant.

## Properties

### **count**
`read-only count: minecraftcommon.NumberRange;`

The value range from which the function randomly chooses the number of extra items to drop. Contains minimum and maximum values.

Type: [*@minecraft/common.NumberRange*](../../../scriptapi/minecraft/common/NumberRange.md)
