---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/PlayerStartBreakingBlockAfterEvent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# PlayerStartBreakingBlockAfterEvent Class

## Extends
- [*BlockEvent*](BlockEvent.md)

Contains information regarding an event after a player starts breaking a block.

## Properties

### **blockPermutation**
`read-only blockPermutation: BlockPermutation;`

The permutation of the block that the player is starting to break.

Type: [*BlockPermutation*](BlockPermutation.md)

### **face**
`read-only face: Direction;`

The face of the block being broken.

Type: [*Direction*](Direction.md)

### **heldItemStack**
`read-only heldItemStack?: ItemStack;`

The item stack that the player is using to break the block, or undefined if empty hand.

Type: [*ItemStack*](ItemStack.md)

### **player**
`read-only player: Player;`

Player that started breaking the block for this event.

Type: [*Player*](Player.md)
