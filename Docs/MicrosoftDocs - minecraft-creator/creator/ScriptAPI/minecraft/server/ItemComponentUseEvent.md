---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/ItemComponentUseEvent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# ItemComponentUseEvent Class

Contains information regarding the use of an item.

## Properties

::: moniker range="=minecraft-bedrock-experimental"
### **handSlot**
`read-only handSlot: HandSlot;`

The hand slot used to trigger the event.

Type: [*HandSlot*](HandSlot.md)

> [!CAUTION]
> This property is still in pre-release.  Its signature may change or it may be removed in future releases.
::: moniker-end

### **itemStack**
`read-only itemStack?: ItemStack;`

The item stack when the item was used.

Type: [*ItemStack*](ItemStack.md)

### **source**
`read-only source: Player;`

The player who used the item.

Type: [*Player*](Player.md)
