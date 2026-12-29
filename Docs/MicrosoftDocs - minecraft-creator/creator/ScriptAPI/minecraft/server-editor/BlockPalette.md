---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/BlockPalette.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# BlockPalette Class

## Methods
- [constructor](#constructor)
- [getItem](#getitem)
- [removeItemAt](#removeitemat)
- [removeItems](#removeitems)
- [setItem](#setitem)

### **constructor**
`
new BlockPalette()
`

**Returns** [*BlockPalette*](BlockPalette.md)

### **getItem**
`
getItem(index: number): IBlockPaletteItem
`

#### **Parameters**
- **index**: *number*

**Returns** [*IBlockPaletteItem*](IBlockPaletteItem.md)
  
Notes:
- This function can throw errors.
  - Throws [*@minecraft/common.ArgumentOutOfBoundsError*](../../../scriptapi/minecraft/common/ArgumentOutOfBoundsError.md)

### **removeItemAt**
`
removeItemAt(index: number): void
`

#### **Parameters**
- **index**: *number*
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can throw errors.
  - Throws [*@minecraft/common.ArgumentOutOfBoundsError*](../../../scriptapi/minecraft/common/ArgumentOutOfBoundsError.md)

### **removeItems**
`
removeItems(): void
`
  
Notes:
- This function can't be called in restricted-execution mode.

### **setItem**
`
setItem(blockPaletteItem: IBlockPaletteItem, index: number): void
`

#### **Parameters**
- **blockPaletteItem**: [*IBlockPaletteItem*](IBlockPaletteItem.md)
- **index**: *number*
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can throw errors.
  - Throws [*@minecraft/common.ArgumentOutOfBoundsError*](../../../scriptapi/minecraft/common/ArgumentOutOfBoundsError.md)
