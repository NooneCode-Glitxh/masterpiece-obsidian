---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/ItemComponentUseOnEvent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# ItemComponentUseOnEvent Class

## Extends
- [*ItemUseOnEvent*](ItemUseOnEvent.md)

Contains information regarding the use of an item on a block via a component.

## Properties

::: moniker range="=minecraft-bedrock-experimental"
### **handSlot**
`read-only handSlot: HandSlot;`

The hand slot used to trigger the event.

Type: [*HandSlot*](HandSlot.md)

> [!CAUTION]
> This property is still in pre-release.  Its signature may change or it may be removed in future releases.
::: moniker-end

### **source**
`read-only source: Entity;`

The entity that used the item on the block.

Type: [*Entity*](Entity.md)

### **usedOnBlockPermutation**
`read-only usedOnBlockPermutation: BlockPermutation;`

The block permutation that the item was used on.

Type: [*BlockPermutation*](BlockPermutation.md)
