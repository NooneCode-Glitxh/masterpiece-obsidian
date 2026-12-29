---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/EntityKilledCondition.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# EntityKilledCondition Class

## Extends
- [*LootItemCondition*](LootItemCondition.md)

Loot item condition that checks the entity type of the entity dropping its loot.

## Properties

### **entityType**
`read-only entityType: string;`

The entity type required for this condition to pass. Example: 'minecraft:skeleton'.

Type: *string*
