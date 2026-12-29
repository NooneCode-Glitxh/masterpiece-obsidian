---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/LootTableEntry.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# LootTableEntry Class

## Extends
- [*LootPoolEntry*](LootPoolEntry.md)

Represents a loot pool entry containing another separate, nested loot table.

## Properties

### **lootTable**
`read-only lootTable: LootTable;`

Gets the loot table stored as a subtable in the parent loot pool.

Type: [*LootTable*](LootTable.md)
