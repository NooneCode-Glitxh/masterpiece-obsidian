---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/PlayerBreakBlockAfterEvent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# PlayerBreakBlockAfterEvent Class

## Extends
- [*BlockEvent*](BlockEvent.md)

Contains information regarding an event after a player breaks a block.

## Properties

### **brokenBlockPermutation**
`read-only brokenBlockPermutation: BlockPermutation;`

Returns permutation information about this block before it was broken.

Type: [*BlockPermutation*](BlockPermutation.md)

### **itemStackAfterBreak**
`read-only itemStackAfterBreak?: ItemStack;`

The item stack that was used to break the block after the block was broken, or undefined if empty hand.

Type: [*ItemStack*](ItemStack.md)

### **itemStackBeforeBreak**
`read-only itemStackBeforeBreak?: ItemStack;`

The item stack that was used to break the block before the block was broken, or undefined if empty hand.

Type: [*ItemStack*](ItemStack.md)

### **player**
`read-only player: Player;`

Player that broke the block for this event.

Type: [*Player*](Player.md)
