---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/LootItem.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# LootItem Class

## Extends
- [*LootPoolEntry*](LootPoolEntry.md)

Represents a loot pool entry containing an item to drop.

## Properties

### **conditions**
`read-only conditions: LootItemCondition[];`

Type: [*LootItemCondition*](LootItemCondition.md)[]

### **functions**
`read-only functions: LootItemFunction[];`

Type: [*LootItemFunction*](LootItemFunction.md)[]

### **name**
`read-only name?: ItemType;`

The name of the item contained in this entry.

Type: [*ItemType*](ItemType.md)
