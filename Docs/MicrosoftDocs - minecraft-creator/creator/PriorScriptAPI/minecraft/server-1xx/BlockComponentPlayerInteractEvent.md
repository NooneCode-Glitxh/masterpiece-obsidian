---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/PriorScriptAPI/minecraft/server-1xx/BlockComponentPlayerInteractEvent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# BlockComponentPlayerInteractEvent Class (Version 1.x.x)

> [!IMPORTANT]
> This documentation is for an older version of this module. Go to the latest documentation [*here*](../../../scriptapi/minecraft/server/BlockComponentPlayerInteractEvent.md).

## Extends
- [*BlockEvent*](BlockEvent.md)

Contains information regarding a specific block being interacted with.

## Properties

### **face**
`read-only face: Direction;`

The block face that was interacted with.

Type: [*Direction*](Direction.md)

### **faceLocation**
`read-only faceLocation?: Vector3;`

Location relative to the bottom north-west corner of the block that the player interacted with.

Type: [*Vector3*](Vector3.md)

### **player**
`read-only player?: Player;`

The player that interacted with this block.

Type: [*Player*](Player.md)
