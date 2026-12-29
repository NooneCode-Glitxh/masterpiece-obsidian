---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/RandomChanceWithLootingCondition.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# RandomChanceWithLootingCondition Class

## Extends
- [*LootItemCondition*](LootItemCondition.md)

Loot item condition that applies a given value to the chances that loot will drop, modified by the level of looting enchantment on the tool used.

## Properties

### **chance**
`read-only chance: number;`

The base chance, from 0.0-1.0, that loot will drop. Will be modified by the 'lootingMultiplier' value.

Type: *number*

### **lootingMultiplier**
`read-only lootingMultiplier: number;`

The increase in drop chance per looting enchant level.

Type: *number*
