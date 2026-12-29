---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/KilledByEntityCondition.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# KilledByEntityCondition Class

## Extends
- [*LootItemCondition*](LootItemCondition.md)

Loot item condition that checks whether or not the drop source was killed by a specific type of entity.

## Properties

### **entityType**
`read-only entityType: string;`

The entity type required for this condition to pass. Example: 'minecraft:skeleton'.

Type: *string*
