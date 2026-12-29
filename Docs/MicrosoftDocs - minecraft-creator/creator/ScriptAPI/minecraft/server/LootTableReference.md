---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/LootTableReference.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# LootTableReference Class

## Extends
- [*LootPoolEntry*](LootPoolEntry.md)

Represents a loot pool entry containing a reference to another loot table, described by its path.

## Properties

### **path**
`read-only path: string;`

The path to the referenced loot table. Example: `loot_tables/chests/village/village_bundle.json`

Type: *string*
