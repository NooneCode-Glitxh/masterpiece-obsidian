---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/IListPaneBoolEntry.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# IListPaneBoolEntry Interface

## Extends
- *IListPaneEntry*

List Pane button entry

## Properties

### **enabled**
`read-only enabled: boolean;`

Enabled state of the entry.

Type: *boolean*

### **value**
`read-only value: boolean;`

Value of the entry.

Type: *boolean*

## Methods
- [setEnabled](#setenabled)
- [setTooltip](#settooltip)
- [setValue](#setvalue)

### **setEnabled**
`
setEnabled(enabled: true): void
`

Updates enabled state of the entry.

#### **Parameters**
- **enabled**: *true*
  
  New enabled state.

**Returns** *void*

### **setTooltip**
`
setTooltip(tooltip: BasicTooltipContent): void
`

Updates tooltip of the entry.

#### **Parameters**
- **tooltip**: *BasicTooltipContent*
  
  New tooltip.

**Returns** *void*

### **setValue**
`
setValue(value: boolean): void
`

Updates value of the entry.

#### **Parameters**
- **value**: *boolean*
  
  New value.

**Returns** *void*
