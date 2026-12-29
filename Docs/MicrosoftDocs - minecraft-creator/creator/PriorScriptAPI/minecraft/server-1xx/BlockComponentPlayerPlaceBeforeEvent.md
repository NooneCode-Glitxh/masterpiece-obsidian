---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/PriorScriptAPI/minecraft/server-1xx/BlockComponentPlayerPlaceBeforeEvent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# BlockComponentPlayerPlaceBeforeEvent Class (Version 1.x.x)

> [!IMPORTANT]
> This documentation is for an older version of this module. Go to the latest documentation [*here*](../../../scriptapi/minecraft/server/BlockComponentPlayerPlaceBeforeEvent.md).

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

The block face that was placed onto.

Type: [*Direction*](Direction.md)

### **permutationToPlace**
`permutationToPlace: BlockPermutation;`

The block permutation that will be placed if the event is not cancelled. If set to a different block permutation, that permutation will be placed instead.

Type: [*BlockPermutation*](BlockPermutation.md)

### **player**
`read-only player?: Player;`

The player that is placing this block.

Type: [*Player*](Player.md)
