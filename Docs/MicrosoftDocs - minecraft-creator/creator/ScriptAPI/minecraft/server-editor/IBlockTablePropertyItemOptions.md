---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/IBlockTablePropertyItemOptions.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# IBlockTablePropertyItemOptions Interface

## Extends
- *IPropertyItemOptionsBase*

Properties of block table item

## Properties

### **displayMode**
`displayMode?: BlockTableDisplayMode;`

Table display mode enum value

Type: *BlockTableDisplayMode*

### **entries**
`entries?: Map<string, IBlockTableEntryInfo>;`

Map of block entries in the block table.

Type: *Map<string, IBlockTableEntryInfo>*

### **hiddenLabel**
`hiddenLabel?: boolean;`

If true label text will be hidden. It will be visible by default.

Type: *boolean*

### **onOperationClick**
`onOperationClick?: (arg0: string, arg1: BlockTableOperationType, arg2: string) => void;`

This callback is called when UI control operation is selected from the UI.

Type: (arg0: *string*, arg1: *BlockTableOperationType*, arg2: *string*) => *void*

### **title**
`title?: LocalizedString;`

Localized title of the property item.

Type: *LocalizedString*

### **tooltip**
`tooltip?: LocalizedString;`

Tooltip description of the property item.

Type: *LocalizedString*
