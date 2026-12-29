---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/IListPaneImageEntry.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# IListPaneImageEntry Interface

## Extends
- *IListPaneEntry*

List Pane image entry

## Properties

### **value**
`read-only value: Readonly<ImageResourceData>;`

Value of the entry.

Type: *Readonly<ImageResourceData>*

## Methods
- [setValue](#setvalue)

### **setValue**
`
setValue(value: ImageResourceData): void
`

Updates value of the entry.

#### **Parameters**
- **value**: *ImageResourceData*
  
  New value.

**Returns** *void*
