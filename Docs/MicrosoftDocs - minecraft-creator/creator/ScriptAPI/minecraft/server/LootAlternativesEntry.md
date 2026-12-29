---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/LootAlternativesEntry.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# LootAlternativesEntry Class

> [!CAUTION]
> This class is still in pre-release.  Its signature may change or it may be removed in future releases.

## Extends
- [*LootPoolEntry*](LootPoolEntry.md)

Represents a loot pool entry that resolves to the first of its children whose conditions pass. Children after the selected one are not evaluated. Its own weight and quality are always 1 and 0; the pool uses the weight and quality of the selected child.

## Properties

### **children**
`read-only children: LootPoolEntry[];`

The child entries of this entry, in the order they are evaluated.

Type: [*LootPoolEntry*](LootPoolEntry.md)[]

### **conditions**
`read-only conditions: LootItemCondition[];`

The conditions that must pass before any of the children are evaluated.

Type: [*LootItemCondition*](LootItemCondition.md)[]
