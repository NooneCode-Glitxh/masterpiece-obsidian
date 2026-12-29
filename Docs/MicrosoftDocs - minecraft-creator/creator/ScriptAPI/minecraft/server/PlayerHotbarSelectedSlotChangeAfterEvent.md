---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/PlayerHotbarSelectedSlotChangeAfterEvent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# PlayerHotbarSelectedSlotChangeAfterEvent Class

Contains information regarding an event after changing the selected hotbar slot for a player.

## Properties

### **itemStack**
`read-only itemStack?: ItemStack;`

The item stack of the new slot selected.

Type: [*ItemStack*](ItemStack.md)

### **newSlotSelected**
`read-only newSlotSelected: number;`

The new hotbar slot index selected.

Type: *number*

### **player**
`read-only player: Player;`

Source Player for this event.

Type: [*Player*](Player.md)

### **previousSlotSelected**
`read-only previousSlotSelected: number;`

The previous hotbar slot index selected.

Type: *number*
