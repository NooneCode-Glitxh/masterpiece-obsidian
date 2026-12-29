---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/SetItemDataFunction.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# SetItemDataFunction Class

## Extends
- [*LootItemFunction*](LootItemFunction.md)

Loot item function that modifies the data value of the item dropped.

## Properties

### **data**
`read-only data: minecraftcommon.NumberRange;`

The value range from which the function randomly chooses the data value to assign. Contains minimum and maximum values.

Type: [*@minecraft/common.NumberRange*](../../../scriptapi/minecraft/common/NumberRange.md)
