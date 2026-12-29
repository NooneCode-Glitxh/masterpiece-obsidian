---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/PlayerInventoryItemChangeAfterEvent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# PlayerInventoryItemChangeAfterEvent Class

Contains information regarding an event after a player's inventory item changes.

## Properties

### **beforeItemStack**
`read-only beforeItemStack?: ItemStack;`

The previous item stack.

Type: [*ItemStack*](ItemStack.md)

### **inventoryType**
`read-only inventoryType: PlayerInventoryType;`

Inventory type.

Type: [*PlayerInventoryType*](PlayerInventoryType.md)

### **itemStack**
`read-only itemStack?: ItemStack;`

The new item stack.

Type: [*ItemStack*](ItemStack.md)

### **player**
`read-only player: Player;`

Source Player for this event.

Type: [*Player*](Player.md)

### **slot**
`read-only slot: number;`

The slot index with the change.

Type: *number*
