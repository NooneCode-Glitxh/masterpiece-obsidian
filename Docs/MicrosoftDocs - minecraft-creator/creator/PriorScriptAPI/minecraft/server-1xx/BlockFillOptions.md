---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/PriorScriptAPI/minecraft/server-1xx/BlockFillOptions.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# BlockFillOptions Interface (Version 1.x.x)

> [!IMPORTANT]
> This documentation is for an older version of this module. Go to the latest documentation [*here*](../../../scriptapi/minecraft/server/BlockFillOptions.md).

Contains additional options for a block fill operation.

## Properties

### **blockFilter**
`blockFilter?: BlockFilter;`

When specified, the fill operation will include / exclude the blocks added to the block filter.

Type: [*BlockFilter*](BlockFilter.md)

### **ignoreChunkBoundErrors**
`ignoreChunkBoundErrors?: boolean;`

When true fillBlocks will not error if part of the fill volume is outside of loaded chunks bounds. Instead it will just fill the blocks that are inside the loaded chunk bounds and ignoring blocks outside.

Type: *boolean*
