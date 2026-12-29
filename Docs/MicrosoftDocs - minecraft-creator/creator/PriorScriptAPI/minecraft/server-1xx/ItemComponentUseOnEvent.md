---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/PriorScriptAPI/minecraft/server-1xx/ItemComponentUseOnEvent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# ItemComponentUseOnEvent Class (Version 1.x.x)

> [!IMPORTANT]
> This documentation is for an older version of this module. Go to the latest documentation [*here*](../../../scriptapi/minecraft/server/ItemComponentUseOnEvent.md).

## Extends
- [*ItemUseOnEvent*](ItemUseOnEvent.md)

Contains information regarding the use of an item on a block via a component.

## Properties

### **source**
`read-only source: Entity;`

The entity that used the item on the block.

Type: [*Entity*](Entity.md)

### **usedOnBlockPermutation**
`read-only usedOnBlockPermutation: BlockPermutation;`

The block permutation that the item was used on.

Type: [*BlockPermutation*](BlockPermutation.md)
