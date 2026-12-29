---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/IModalControlPane.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# IModalControlPane Interface

## Extends
- *IPane*

A sub pane for modal control elements.

## Methods
- [addBool](#addbool)
- [addButton](#addbutton)
- [addButtonPane](#addbuttonpane)
- [addDivider](#adddivider)

### **addBool**
`
addBool(value: IObservableProp<boolean>, options?: IBoolPropertyItemOptions): IBoolPropertyItem
`

Adds a togglable boolean item to the pane.

#### **Parameters**
- **value**: *IObservableProp<boolean>*
- **options**?: *IBoolPropertyItemOptions*

**Returns** *IBoolPropertyItem*

### **addButton**
`
addButton(action: ButtonPropertyItemSupportedActionTypes, options?: IButtonPropertyItemOptions): IButtonPropertyItem
`

Adds a button to the pane and binds the specified action to the button activation.

#### **Parameters**
- **action**: *ButtonPropertyItemSupportedActionTypes*
- **options**?: *IButtonPropertyItemOptions*

**Returns** *IButtonPropertyItem*

### **addButtonPane**
`
addButtonPane(options?: IButtonPanePropertyItemOptions): IButtonPanePropertyItem
`

Adds a pane for grouped button layout.

#### **Parameters**
- **options**?: *IButtonPanePropertyItemOptions*

**Returns** *IButtonPanePropertyItem*

### **addDivider**
`
addDivider(options?: IDividerPropertyItemOptions): IPropertyItemBase
`

Adds an divider item to the pane.

#### **Parameters**
- **options**?: *IDividerPropertyItemOptions*

**Returns** *IPropertyItemBase*
