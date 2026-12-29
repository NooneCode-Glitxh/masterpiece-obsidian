---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/IListPaneButtonEntry.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# IListPaneButtonEntry Interface

## Extends
- *IListPaneEntry*

List Pane button entry

## Properties

### **enabled**
`read-only enabled: boolean;`

Enabled state of the entry.

Type: *boolean*

## Methods
- [setEnabled](#setenabled)
- [setIcon](#seticon)
- [setTitle](#settitle)
- [setTooltip](#settooltip)

### **setEnabled**
`
setEnabled(enabled: true): void
`

Updates enabled state of the entry.

#### **Parameters**
- **enabled**: *true*
  
  New enabled state.

**Returns** *void*

### **setIcon**
`
setIcon(icon: string): void
`

Updates icon of the entry.

#### **Parameters**
- **icon**: *string*
  
  New icon.

**Returns** *void*

### **setTitle**
`
setTitle(title: string): void
`

Updates title of the entry.

#### **Parameters**
- **title**: *string*
  
  New title.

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
