---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/PlayerPlaceBlockAfterEvent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# PlayerPlaceBlockAfterEvent Class

## Extends
- [*BlockEvent*](BlockEvent.md)

Contains information regarding an event where a player places a block.

## Properties

::: moniker range="=minecraft-bedrock-experimental"
### **handSlot**
`read-only handSlot: HandSlot;`

The hand slot used to place the block.

Type: [*HandSlot*](HandSlot.md)

> [!CAUTION]
> This property is still in pre-release.  Its signature may change or it may be removed in future releases.
::: moniker-end

### **player**
`read-only player: Player;`

Player that placed the block for this event.

Type: [*Player*](Player.md)
