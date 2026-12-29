---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/PriorScriptAPI/minecraft/server-1xx/ItemComponentMineBlockEvent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# ItemComponentMineBlockEvent Class (Version 1.x.x)

> [!IMPORTANT]
> This documentation is for an older version of this module. Go to the latest documentation [*here*](../../../scriptapi/minecraft/server/ItemComponentMineBlockEvent.md).

Contains information regarding the mining of a block using an item.

## Properties

### **block**
`read-only block: Block;`

The block impacted by this event.

Type: [*Block*](Block.md)

### **itemStack**
`read-only itemStack?: ItemStack;`

The item stack used to mine the block.

Type: [*ItemStack*](ItemStack.md)

### **minedBlockPermutation**
`read-only minedBlockPermutation: BlockPermutation;`

The block permutation that was mined.

Type: [*BlockPermutation*](BlockPermutation.md)

### **source**
`read-only source: Entity;`

The entity that mined the block.

Type: [*Entity*](Entity.md)
