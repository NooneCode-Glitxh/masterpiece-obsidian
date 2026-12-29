---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/IButtonPanePropertyItem.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# IButtonPanePropertyItem Interface

## Extends
- *IPropertyItemBase*
- *IPane*

A property item pane which supports multiple buttons

## Methods
- [addButton](#addbutton)

### **addButton**
`
addButton(action: ButtonPropertyItemSupportedActionTypes, options?: IButtonPropertyItemOptions): IButtonPropertyItem
`

Adds a button to the pane and binds the specified action to the button interaction.

#### **Parameters**
- **action**: *ButtonPropertyItemSupportedActionTypes*
- **options**?: *IButtonPropertyItemOptions*

**Returns** *IButtonPropertyItem*
