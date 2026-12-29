---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/BlockComponentEntityEvent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# BlockComponentEntityEvent Class

## Extends
- [*BlockEvent*](BlockEvent.md)

Contains information regarding an event sent by an entity to this block in the world.

## Properties

### **blockPermutation**
`read-only blockPermutation: BlockPermutation;`

Returns permutation information about the block receiving the event.

Type: [*BlockPermutation*](BlockPermutation.md)

### **entitySource**
`read-only entitySource: Entity;`

The entity that sent the event.

Type: [*Entity*](Entity.md)

### **name**
`read-only name: string;`

Name of the event fired by the entity.

Type: *string*
