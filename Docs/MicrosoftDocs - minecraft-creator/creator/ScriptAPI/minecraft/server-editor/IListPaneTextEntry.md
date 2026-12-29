---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/IListPaneTextEntry.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# IListPaneTextEntry Interface

## Extends
- *IListPaneEntry*

List Pane text entry

## Properties

### **value**
`read-only value: Readonly<LocalizedString>;`

Value of the entry.

Type: *Readonly<LocalizedString>*

## Methods
- [setValue](#setvalue)

### **setValue**
`
setValue(value: LocalizedString): void
`

Updates value of the entry.

#### **Parameters**
- **value**: *LocalizedString*
  
  New value.

**Returns** *void*
