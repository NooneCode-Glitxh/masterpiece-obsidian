---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/RandomBlockStateFunction.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# RandomBlockStateFunction Class

## Extends
- [*LootItemFunction*](LootItemFunction.md)

Loot item function that randomly modifies the block state of the item dropped.

## Properties

### **blockState**
`read-only blockState: string;`

Type: *string*

### **values**
`read-only values: minecraftcommon.NumberRange;`

The range from which the function randomly chooses the value to assign to the given block state. Contains minimum and maximum values.

Type: [*@minecraft/common.NumberRange*](../../../scriptapi/minecraft/common/NumberRange.md)
