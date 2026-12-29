---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/WidgetGroup.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# WidgetGroup Class

## Properties

### **selectedWidgetCount**
`read-only selectedWidgetCount: number;`

Type: *number*

Notes:
  - This property can throw errors when used.
    - Throws [*InvalidWidgetGroupError*](InvalidWidgetGroupError.md)

### **visible**
`visible: boolean;`

Type: *boolean*

Notes:
  - This property can't be edited in restricted-execution mode.

### **visibleBounds**
`visibleBounds: boolean;`

Type: *boolean*

Notes:
  - This property can't be edited in restricted-execution mode.

## Methods
- [createWidget](#createwidget)
- [delete](#delete)
- [deleteWidget](#deletewidget)
- [deselectAllWidgets](#deselectallwidgets)
- [selectAllWidgets](#selectallwidgets)

### **createWidget**
`
createWidget(location: minecraftserver.Vector3, options?: WidgetCreateOptions): Widget
`

#### **Parameters**
- **location**: [*@minecraft/server.Vector3*](../../../scriptapi/minecraft/server/Vector3.md)
- **options**?: [*WidgetCreateOptions*](WidgetCreateOptions.md) = `null`

**Returns** [*Widget*](Widget.md)
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can throw errors.

### **delete**
`
delete(): void
`
  
Notes:
- This function can't be called in restricted-execution mode.

### **deleteWidget**
`
deleteWidget(widgetToDelete: Widget): void
`

#### **Parameters**
- **widgetToDelete**: [*Widget*](Widget.md)
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can throw errors.

### **deselectAllWidgets**
`
deselectAllWidgets(): void
`
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can throw errors.
  - Throws [*InvalidWidgetGroupError*](InvalidWidgetGroupError.md)

### **selectAllWidgets**
`
selectAllWidgets(): void
`
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can throw errors.
  - Throws [*InvalidWidgetGroupError*](InvalidWidgetGroupError.md)
