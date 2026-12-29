---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/BlockSearchOptions.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# BlockSearchOptions Interface

## Extends
- [*BlockFilter*](BlockFilter.md)

Options for finding blocks.

## Properties

### **includeLiquidBlocks**
`includeLiquidBlocks?: boolean;`

When true, includes liquid blocks.

Type: *boolean*

### **includePassableBlocks**
`includePassableBlocks?: boolean;`

When true, includes passable blocks, such as vines and flowers.

Type: *boolean*

### **maxDistance**
`maxDistance?: number;`

Maximum search distance, in blocks. Vertical searches use whole blocks.

Type: *number*
