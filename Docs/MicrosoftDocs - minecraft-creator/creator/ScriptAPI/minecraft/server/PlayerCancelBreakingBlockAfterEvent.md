---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/PlayerCancelBreakingBlockAfterEvent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# PlayerCancelBreakingBlockAfterEvent Class

## Extends
- [*BlockEvent*](BlockEvent.md)

Contains information regarding an event after a player cancels breaking a block.

## Properties

### **blockPermutation**
`read-only blockPermutation: BlockPermutation;`

The permutation of the block that the player cancelled breaking.

Type: [*BlockPermutation*](BlockPermutation.md)

### **breakProgress**
`read-only breakProgress: number;`

The progress of breaking the block when the player cancelled in the exclusive range (0, 1).

Type: *number*

### **face**
`read-only face: Direction;`

The face of the block that was being broken.

Type: [*Direction*](Direction.md)

### **heldItemStack**
`read-only heldItemStack?: ItemStack;`

The item stack that the player was using to break the block, or undefined if empty hand.

Type: [*ItemStack*](ItemStack.md)

### **player**
`read-only player: Player;`

Player that cancelled breaking the block for this event.

Type: [*Player*](Player.md)
