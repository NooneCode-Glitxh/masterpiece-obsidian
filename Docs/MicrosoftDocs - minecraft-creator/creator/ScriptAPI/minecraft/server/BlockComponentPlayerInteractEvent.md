---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/BlockComponentPlayerInteractEvent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# BlockComponentPlayerInteractEvent Class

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

::: moniker range="=minecraft-bedrock-experimental"
### **handSlot**
`read-only handSlot: HandSlot;`

The hand slot used to interact with the block.

Type: [*HandSlot*](HandSlot.md)

> [!CAUTION]
> This property is still in pre-release.  Its signature may change or it may be removed in future releases.
::: moniker-end

### **player**
`read-only player?: Player;`

The player that interacted with this block.

Type: [*Player*](Player.md)
