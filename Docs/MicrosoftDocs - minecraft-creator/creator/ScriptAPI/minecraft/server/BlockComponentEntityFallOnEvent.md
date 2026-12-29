---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/BlockComponentEntityFallOnEvent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# BlockComponentEntityFallOnEvent Class

## Extends
- [*BlockEvent*](BlockEvent.md)

Contains information regarding an entity falling onto a specific block.

## Properties

### **entity**
`read-only entity?: Entity;`

The entity that fell onto the block.

Type: [*Entity*](Entity.md)

### **fallDistance**
`read-only fallDistance: number;`

The distance that the entity fell onto this block with.

Type: *number*
