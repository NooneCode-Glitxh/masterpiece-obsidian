---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/PriorScriptAPI/minecraft/server-1xx/ItemUseOnEvent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# ItemUseOnEvent Class (Version 1.x.x)

> [!IMPORTANT]
> This documentation is for an older version of this module. Go to the latest documentation [*here*](../../../scriptapi/minecraft/server/ItemUseOnEvent.md).

## Classes that extend ItemUseOnEvent
- [*ItemComponentUseOnEvent*](ItemComponentUseOnEvent.md)

Contains information regarding the use of an item on a block.

## Properties

### **block**
`read-only block: Block;`

The block impacted by this event.

Type: [*Block*](Block.md)

### **blockFace**
`read-only blockFace: Direction;`

The face of the block that the item was used on.

Type: [*Direction*](Direction.md)

### **faceLocation**
`read-only faceLocation: Vector3;`

Location relative to the bottom north-west corner of the block that the item was used on.

Type: [*Vector3*](Vector3.md)

### **itemStack**
`read-only itemStack: ItemStack;`

The item stack used on the block.

Type: [*ItemStack*](ItemStack.md)
