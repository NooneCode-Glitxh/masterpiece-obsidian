---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/RandomRegionalDifficultyChanceCondition.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# RandomRegionalDifficultyChanceCondition Class

## Extends
- [*LootItemCondition*](LootItemCondition.md)

Loot item condition that applies a given value to the chances that loot will drop, modified by the region the drop is happening within.

## Properties

### **maxChance**
`read-only maxChance: number;`

The base chance, from 0.0-1.0, that loot will drop. Will be modified by the current region's multiplier.

Type: *number*
