---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/BlockRaycastOptions.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# BlockRaycastOptions Interface

## Extends
- [*BlockFilter*](BlockFilter.md)

Contains additional options for configuring a block raycast query.

## Properties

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

When true, keeps fractional distances and checks the full ray. Defaults to false.

Type: *boolean*

> [!CAUTION]
> This property is still in pre-release.  Its signature may change or it may be removed in future releases.
::: moniker-end
