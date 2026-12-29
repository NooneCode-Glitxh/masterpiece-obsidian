---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/PlayerCursorItemReleaseAfterEvent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# PlayerCursorItemReleaseAfterEvent Class

Contains information about an item moved from a player's cursor to a container.

## Properties

### **item**
`read-only item: ItemStack;`

The item stack from the player's cursor.

Type: [*ItemStack*](ItemStack.md)

### **player**
`read-only player: Player;`

The player whose cursor item changed.

Type: [*Player*](Player.md)
