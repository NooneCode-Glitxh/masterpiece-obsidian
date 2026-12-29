---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/SetOminousBottleFunction.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# SetOminousBottleFunction Class

## Extends
- [*LootItemFunction*](LootItemFunction.md)

Loot item function that modifies an ominous bottle's amplifier value.

## Properties

### **amplifier**
`read-only amplifier: minecraftcommon.NumberRange;`

The value range from which the function randomly chooses the amplifier value to assign. Contains minimum and maximum values.

Type: [*@minecraft/common.NumberRange*](../../../scriptapi/minecraft/common/NumberRange.md)
