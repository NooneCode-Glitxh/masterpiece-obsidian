---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/IListViewControlPane.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# IListViewControlPane Interface

## Properties

### **id**
`read-only id: string;`

Unique identifier

Type: *string*

### **isFilterActive**
`read-only isFilterActive: boolean;`

Active state of the filter

Type: *boolean*

### **visible**
`read-only visible: boolean;`

Visible state of the pane

Type: *boolean*

## Methods
- [getActionState](#getactionstate)
- [setActionEnabledState](#setactionenabledstate)
- [setActionStates](#setactionstates)
- [setVisible](#setvisible)
- [updateActionState](#updateactionstate)

### **getActionState**
`
getActionState(id: string): ListViewControlActionState | undefined
`

Returns the state of an existing action

#### **Parameters**
- **id**: *string*
  
  Identifier for the action

**Returns** *ListViewControlActionState* | *undefined*

### **setActionEnabledState**
`
setActionEnabledState(id: string, enabled: boolean): void
`

Updates enabled state of the existing action

#### **Parameters**
- **id**: *string*
  
  Identifier for the action
- **enabled**: *boolean*
  
  New action enabled state

**Returns** *void*

### **setActionStates**
`
setActionStates(newActions: ListViewControlAction[]): void
`

Updates existing actions

#### **Parameters**
- **newActions**: *ListViewControlAction*[]
  
  New actions

**Returns** *void*

### **setVisible**
`
setVisible(visible: boolean): void
`

Updates visible state of the pane

#### **Parameters**
- **visible**: *boolean*
  
  New visibility state

**Returns** *void*

### **updateActionState**
`
updateActionState(id: string, newState: ListViewControlActionState): void
`

Updates action item state for the view control

#### **Parameters**
- **id**: *string*
  
  Identifier for the action
- **newState**: *ListViewControlActionState*
  
  New action state

**Returns** *void*
