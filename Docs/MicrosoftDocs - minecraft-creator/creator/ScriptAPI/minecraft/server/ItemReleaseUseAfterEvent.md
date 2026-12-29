---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/ItemReleaseUseAfterEvent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# ItemReleaseUseAfterEvent Class

Contains information related to a chargeable item when the player has finished using the item and released the build action.

## Properties

::: moniker range="=minecraft-bedrock-experimental"
### **handSlot**
`read-only handSlot?: HandSlot;`

The hand slot in which the item was being used, or undefined if no item was being used.

Type: [*HandSlot*](HandSlot.md)

> [!CAUTION]
> This property is still in pre-release.  Its signature may change or it may be removed in future releases.
::: moniker-end

### **itemStack**
`read-only itemStack?: ItemStack;`

Returns the item stack that triggered this item event.

Type: [*ItemStack*](ItemStack.md)

### **source**
`read-only source: Player;`

Returns the source entity that triggered this item event.

Type: [*Player*](Player.md)

### **useDuration**
`read-only useDuration: number;`

Returns the time, in ticks, for the remaining duration left before the charge completes its cycle.

Type: *number*
