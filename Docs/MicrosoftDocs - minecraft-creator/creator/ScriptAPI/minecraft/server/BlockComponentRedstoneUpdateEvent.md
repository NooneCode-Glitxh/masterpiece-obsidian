---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/BlockComponentRedstoneUpdateEvent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# BlockComponentRedstoneUpdateEvent Class

## Extends
- [*BlockEvent*](BlockEvent.md)

Contains information regarding a specific block redstone update event.

## Properties

::: moniker range="=minecraft-bedrock-experimental"
### **firstUpdate**
`read-only firstUpdate: boolean;`

The first update event for the redstone component.

Type: *boolean*

> [!CAUTION]
> This property is still in pre-release.  Its signature may change or it may be removed in future releases.
::: moniker-end

### **powerLevel**
`read-only powerLevel: number;`

The redstone signal strength passing through this block. It is guaranteed to be >= the `min_power` of the block's 'minecraft:redstone_consumer' component.

Type: *number*

### **previousPowerLevel**
`read-only previousPowerLevel: number;`

The redstone signal strength from the last tick that was passing through this block. It is guaranteed to be >= the `min_power` of the block's 'minecraft:redstone_consumer' component.

Type: *number*
