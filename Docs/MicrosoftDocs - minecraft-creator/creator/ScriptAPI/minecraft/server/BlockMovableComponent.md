---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/BlockMovableComponent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# BlockMovableComponent Class

## Extends
- [*BlockComponent*](BlockComponent.md)

Represents a block that can move (such as a piston).

## Properties

### **movementType**
`read-only movementType: MovementType;`

Type: [*MovementType*](MovementType.md)

Notes:
  - This property can throw errors when used.
    - Throws [*LocationInUnloadedChunkError*](LocationInUnloadedChunkError.md), [*LocationOutOfWorldBoundariesError*](LocationOutOfWorldBoundariesError.md)

### **stickyType**
`read-only stickyType: StickyType;`

Type: [*StickyType*](StickyType.md)

Notes:
  - This property can throw errors when used.
    - Throws [*LocationInUnloadedChunkError*](LocationInUnloadedChunkError.md), [*LocationOutOfWorldBoundariesError*](LocationOutOfWorldBoundariesError.md)

## Constants

### **componentId**
`static read-only componentId = "minecraft:movable";`

Type: *string*
