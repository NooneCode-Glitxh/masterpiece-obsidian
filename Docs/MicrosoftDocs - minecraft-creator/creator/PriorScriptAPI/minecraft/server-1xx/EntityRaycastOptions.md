---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/PriorScriptAPI/minecraft/server-1xx/EntityRaycastOptions.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# EntityRaycastOptions Interface (Version 1.x.x)

> [!IMPORTANT]
> This documentation is for an older version of this module. Go to the latest documentation [*here*](../../../scriptapi/minecraft/server/EntityRaycastOptions.md).

## Extends
- [*EntityFilter*](EntityFilter.md)

Contains additional options for an entity raycast operation.

## Properties

### **ignoreBlockCollision**
`ignoreBlockCollision?: boolean;`

If true, blocks will not be considered as blocks that 'stop' the raycast.

Type: *boolean*

### **includeLiquidBlocks**
`includeLiquidBlocks?: boolean;`

If true, liquid blocks will be considered as blocks that 'stop' the raycast.

Type: *boolean*

### **includePassableBlocks**
`includePassableBlocks?: boolean;`

If true, passable blocks like vines and flowers will be considered as blocks that 'stop' the raycast.

Type: *boolean*

### **maxDistance**
`maxDistance?: number;`

Maximum raycast distance, in blocks.

Type: *number*

Notes:
  - This property has a bounds of [`-2147483648`, `2147483647`]
