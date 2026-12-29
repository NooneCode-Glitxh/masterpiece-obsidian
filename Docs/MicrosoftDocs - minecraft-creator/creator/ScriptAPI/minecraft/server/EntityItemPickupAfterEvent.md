---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/EntityItemPickupAfterEvent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# EntityItemPickupAfterEvent Class

Contains information related to an entity having picked up items.

## Properties

### **entity**
`read-only entity: Entity;`

The entity that has picked up the items.

Type: [*Entity*](Entity.md)

### **items**
`read-only items: ItemStack[];`

The list of items the entity has picked up.

Type: [*ItemStack*](ItemStack.md)[]
