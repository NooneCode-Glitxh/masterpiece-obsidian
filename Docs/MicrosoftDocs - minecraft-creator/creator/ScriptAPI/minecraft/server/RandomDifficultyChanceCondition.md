---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/RandomDifficultyChanceCondition.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# RandomDifficultyChanceCondition Class

## Extends
- [*LootItemCondition*](LootItemCondition.md)

Loot item condition that applies given values to the chances that loot will drop based on the current difficulty level.

## Properties

### **chances**
`read-only chances: number[];`

A four-element array containing the chance of a loot drop occurring for each difficulty level, in order: Peaceful, Easy, Normal, Hard.

Type: *number*[]
