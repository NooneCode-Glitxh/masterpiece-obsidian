---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/ICollectionTreeEntryItem.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# ICollectionTreeEntryItem Interface

## Properties

### **enabled**
`read-only enabled: boolean;`

Enabled state of the entry.

Type: *boolean*

### **parentEntry**
`read-only parentEntry: ICollectionTreeEntry;`

Tree entry that owns the item.

Type: *ICollectionTreeEntry*

### **type**
`read-only type: CollectionTreeEntryItemType;`

Type of the item.

Type: *CollectionTreeEntryItemType*

### **visible**
`read-only visible: boolean;`

Visibility state of the entry.

Type: *boolean*

## Methods
- [setEnabled](#setenabled)
- [setTitle](#settitle)
- [setTooltip](#settooltip)
- [setVisible](#setvisible)

### **setEnabled**
`
setEnabled(enabled: boolean): void
`

Updates enabled state of the item.

#### **Parameters**
- **enabled**: *boolean*
  
  New value.

**Returns** *void*

### **setTitle**
`
setTitle(title: LocalizedString | undefined): void
`

Updates title of the item.

#### **Parameters**
- **title**: *LocalizedString* | *undefined*
  
  New title.

**Returns** *void*

### **setTooltip**
`
setTooltip(title: BasicTooltipContent | undefined): void
`

Updates tooltip of the item.

#### **Parameters**
- **title**: *BasicTooltipContent* | *undefined*

**Returns** *void*

### **setVisible**
`
setVisible(visible: boolean): void
`

Updates visibility of the item.

#### **Parameters**
- **visible**: *boolean*
  
  New value.

**Returns** *void*
