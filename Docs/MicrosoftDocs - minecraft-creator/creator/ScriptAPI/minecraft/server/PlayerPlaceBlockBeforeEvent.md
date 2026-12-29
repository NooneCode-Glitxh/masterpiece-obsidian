---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/PlayerPlaceBlockBeforeEvent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# PlayerPlaceBlockBeforeEvent Class

> [!CAUTION]
> This class is still in pre-release.  Its signature may change or it may be removed in future releases.

## Extends
- [*BlockEvent*](BlockEvent.md)

Contains information regarding an event before a player places a block.

## Properties

### **cancel**
`cancel: boolean;`

If set to true, cancels the block place event.

Type: *boolean*

### **face**
`read-only face: Direction;`

The face of the block that the new block is being placed on.

Type: [*Direction*](Direction.md)

### **faceLocation**
`read-only faceLocation: Vector3;`

Location relative to the bottom north-west corner of the block where the new block is being placed onto.

Type: [*Vector3*](Vector3.md)

### **handSlot**
`read-only handSlot: HandSlot;`

The hand slot used to place the block.

Type: [*HandSlot*](HandSlot.md)

### **permutationToPlace**
`read-only permutationToPlace: BlockPermutation;`

The block permutation that will be placed if the event is not cancelled.

Type: [*BlockPermutation*](BlockPermutation.md)

### **player**
`read-only player: Player;`

Player that is placing the block for this event.

Type: [*Player*](Player.md)
