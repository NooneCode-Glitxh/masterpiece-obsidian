---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/PlayerBreakBlockBeforeEvent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# PlayerBreakBlockBeforeEvent Class

## Extends
- [*BlockEvent*](BlockEvent.md)

Contains information regarding an event before a player breaks a block.

## Properties

### **cancel**
`cancel: boolean;`

If set to true, cancels the block break event.

Type: *boolean*

### **itemStack**
`itemStack?: ItemStack;`

The item stack that is being used to break the block, or undefined if empty hand.

Type: [*ItemStack*](ItemStack.md)

### **player**
`read-only player: Player;`

Player breaking the block for this event.

Type: [*Player*](Player.md)
