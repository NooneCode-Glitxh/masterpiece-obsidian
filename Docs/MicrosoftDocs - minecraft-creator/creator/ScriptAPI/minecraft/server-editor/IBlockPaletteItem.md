---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/IBlockPaletteItem.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# IBlockPaletteItem Class

## Classes that extend IBlockPaletteItem
- [*ProbabilityBlockPaletteItem*](ProbabilityBlockPaletteItem.md)
- [*SimpleBlockPaletteItem*](SimpleBlockPaletteItem.md)

## Methods
- [getBlock](#getblock)
- [getDisplayName](#getdisplayname)
- [getType](#gettype)
- [setBlock](#setblock)

### **getBlock**
`
getBlock(): minecraftserver.BlockType | undefined
`

**Returns** [*@minecraft/server.BlockType*](../../../scriptapi/minecraft/server/BlockType.md) | *undefined*

### **getDisplayName**
`
getDisplayName(): string | undefined
`

**Returns** *string* | *undefined*

### **getType**
`
getType(): BlockPaletteItemType
`

**Returns** [*BlockPaletteItemType*](BlockPaletteItemType.md)

### **setBlock**
`
setBlock(block: minecraftserver.BlockPermutation | minecraftserver.BlockType | string): void
`

#### **Parameters**
- **block**: [*@minecraft/server.BlockPermutation*](../../../scriptapi/minecraft/server/BlockPermutation.md) | [*@minecraft/server.BlockType*](../../../scriptapi/minecraft/server/BlockType.md) | *string*
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can throw errors.
