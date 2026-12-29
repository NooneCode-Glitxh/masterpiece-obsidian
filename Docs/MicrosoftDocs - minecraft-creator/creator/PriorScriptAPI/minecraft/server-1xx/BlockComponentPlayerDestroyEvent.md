---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/PriorScriptAPI/minecraft/server-1xx/BlockComponentPlayerDestroyEvent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# BlockComponentPlayerDestroyEvent Class (Version 1.x.x)

> [!IMPORTANT]
> This documentation is for an older version of this module.

> [!CAUTION]
> This class is deprecated and will be removed in 2.0.0.

## Extends
- [*BlockEvent*](BlockEvent.md)

Contains information regarding a specific block being destroyed.

## Properties

### **destroyedBlockPermutation**
`read-only destroyedBlockPermutation: BlockPermutation;`

Returns permutation information about this block before it was destroyed.

Type: [*BlockPermutation*](BlockPermutation.md)

> [!CAUTION]
> This property is deprecated and will be removed in 2.0.0.

### **player**
`read-only player?: Player;`

The player that destroyed this block.

Type: [*Player*](Player.md)

> [!CAUTION]
> This property is deprecated and will be removed in 2.0.0.
