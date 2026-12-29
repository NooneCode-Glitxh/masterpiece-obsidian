---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/PlayerCursorItemGrabAfterEvent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# PlayerCursorItemGrabAfterEvent Class

Contains information about an item moved from a container to a player's cursor.

## Properties

### **item**
`read-only item: ItemStack;`

The item stack moved to the player's cursor.

Type: [*ItemStack*](ItemStack.md)

### **player**
`read-only player: Player;`

The player whose cursor item changed.

Type: [*Player*](Player.md)
