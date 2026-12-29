---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/LootPoolEntry.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# LootPoolEntry Class

## Classes that extend LootPoolEntry
- [*EmptyLootItem*](EmptyLootItem.md)
- [*LootItem*](LootItem.md)
- [*LootTableEntry*](LootTableEntry.md)
- [*LootTableReference*](LootTableReference.md)
- [*LootAlternativesEntry*](LootAlternativesEntry.md)

Represents one entry within Loot Table, which describes one possible drop when a loot drop occurs. Can contain an item, another loot table, a path to another loot table, or an empty drop.

## Properties

### **quality**
`read-only quality: number;`

Gets the quality of a given loot pool entry.

Type: *number*

### **subTable**
`read-only subTable?: LootPoolEntry;`

Gets the subtable of a given loot pool entry.

Type: [*LootPoolEntry*](LootPoolEntry.md)

### **weight**
`read-only weight: number;`

Gets the weight of a given loot pool entry.

Type: *number*
