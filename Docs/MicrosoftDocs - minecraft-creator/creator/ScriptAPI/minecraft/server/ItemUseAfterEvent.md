---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/ItemUseAfterEvent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# ItemUseAfterEvent Class

## Classes that extend ItemUseAfterEvent
- [*ItemUseBeforeEvent*](ItemUseBeforeEvent.md)

Contains information related to an item being used on a block. This event fires when an item used by a player successfully triggers an entity interaction.

## Properties

::: moniker range="=minecraft-bedrock-experimental"
### **handSlot**
`read-only handSlot: HandSlot;`

The hand slot used to use the item.

Type: [*HandSlot*](HandSlot.md)

> [!CAUTION]
> This property is still in pre-release.  Its signature may change or it may be removed in future releases.
::: moniker-end

### **itemStack**
`itemStack: ItemStack;`

The impacted item stack that is being used.

Type: [*ItemStack*](ItemStack.md)

### **source**
`read-only source: Player;`

Returns the source entity that triggered this item event.

Type: [*Player*](Player.md)
