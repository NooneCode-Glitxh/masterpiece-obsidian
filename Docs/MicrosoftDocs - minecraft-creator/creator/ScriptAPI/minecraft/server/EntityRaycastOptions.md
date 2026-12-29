---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/EntityRaycastOptions.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# EntityRaycastOptions Interface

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

::: moniker range="=minecraft-bedrock-experimental"
### **usePreciseRaycast**
`usePreciseRaycast?: boolean;`

When true, keeps fractional distances and checks the full ray. Defaults to false. When true, negative distances throw InvalidArgumentError.

Type: *boolean*

> [!CAUTION]
> This property is still in pre-release.  Its signature may change or it may be removed in future releases.
::: moniker-end
