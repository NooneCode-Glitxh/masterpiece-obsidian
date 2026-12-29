---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/IListPaneEntry.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# IListPaneEntry Interface

List Pane entry

## Properties

### **index**
`read-only index: number;`

Sequence index of the entry.

Type: *number*

### **slot**
`read-only slot: IListPaneSlot;`

Slot that owns the entry.

Type: *IListPaneSlot*

### **type**
`read-only type: ListPaneEntryType;`

Type of the entry.

Type: *ListPaneEntryType*

### **visible**
`read-only visible: boolean;`

Visibility state of the entry.

Type: *boolean*

## Methods
- [setVisible](#setvisible)

### **setVisible**
`
setVisible(visible: boolean): void
`

Updates visibility of the entry.

#### **Parameters**
- **visible**: *boolean*
  
  New value.

**Returns** *void*
