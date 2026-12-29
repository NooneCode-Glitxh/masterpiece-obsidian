---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/SetItemCountFunction.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# SetItemCountFunction Class

## Extends
- [*LootItemFunction*](LootItemFunction.md)

Loot item function that modifies the number items that drop from the loot pool entry.

## Properties

### **count**
`read-only count: minecraftcommon.NumberRange;`

The value range from which the function randomly chooses the number of items to drop. Contains minimum and maximum values.

Type: [*@minecraft/common.NumberRange*](../../../scriptapi/minecraft/common/NumberRange.md)
