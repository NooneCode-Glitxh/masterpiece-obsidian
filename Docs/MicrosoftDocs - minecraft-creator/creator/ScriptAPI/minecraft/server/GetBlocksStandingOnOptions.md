---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/GetBlocksStandingOnOptions.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# GetBlocksStandingOnOptions Interface

Contains additional options for getBlockStandingOn and getAllBlocksStandingOn.

## Properties

### **blockFilter**
`blockFilter?: BlockFilter;`

When specified, the function will include / exclude what block(s) are returned based on the block filter.

Type: [*BlockFilter*](BlockFilter.md)

### **ignoreThinBlocks**
`ignoreThinBlocks?: boolean;`

If true, all blocks of height 0.2 or lower like trapdoors and carpets will be ignored, and the block underneath will be returned.

Type: *boolean*
