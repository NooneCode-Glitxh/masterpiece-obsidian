---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/PlayerSwingStartAfterEvent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# PlayerSwingStartAfterEvent Class

Contains information regarding a player starting to swing their arm.

## Properties

::: moniker range="=minecraft-bedrock-experimental"
### **handSlot**
`read-only handSlot: HandSlot;`

The hand slot used to swing.

Type: [*HandSlot*](HandSlot.md)

> [!CAUTION]
> This property is still in pre-release.  Its signature may change or it may be removed in future releases.
::: moniker-end

### **heldItemStack**
`read-only heldItemStack?: ItemStack;`

The item stack in the swinging hand at the start of the swing, or undefined if that hand is empty.

Type: [*ItemStack*](ItemStack.md)

### **player**
`read-only player: Player;`

Source Player for this event.

Type: [*Player*](Player.md)

### **swingSource**
`read-only swingSource: EntitySwingSource;`

The source of the Player swing, see [*@minecraft/server.EntitySwingSource*](../../../scriptapi/minecraft/server/EntitySwingSource.md).

Type: [*EntitySwingSource*](EntitySwingSource.md)
