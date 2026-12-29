---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/IModalToolContainer.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# IModalToolContainer Interface

## Properties

### **currentTools**
`read-only currentTools: IModalTool[];`

Tools within this container.

Type: *IModalTool*[]

### **onBeforeSelectedToolChanged**
`onBeforeSelectedToolChanged: EventSink<BeforeSelectedModalToolChangedEventPayload>;`

Provides an opportunity to cancel a selected-tool change before it is applied.

Type: *EventSink<BeforeSelectedModalToolChangedEventPayload>*

### **onSelectedToolChanged**
`onSelectedToolChanged: EventSink<SelectedModalToolChangedEventPayload>;`

Provides events when the selected modal tool changes.

Type: *EventSink<SelectedModalToolChangedEventPayload>*

## Methods
- [addTool](#addtool)
- [focusToolInputContext](#focustoolinputcontext)
- [getSelectedToolId](#getselectedtoolid)
- [getSortOrder](#getsortorder)
- [removeTool](#removetool)
- [setSelectedToolId](#setselectedtoolid)
- [setSortOrder](#setsortorder)

### **addTool**
`
addTool(id: string, params: ModalToolCreationParameters): IModalTool
`

Create a new tool in the modal tool container represented via button on the tool rail.

#### **Parameters**
- **id**: *string*
  
  Unique identifier for the tool
- **params**: *ModalToolCreationParameters*
  
  Construction parameters for the new tool

**Returns** *IModalTool*

### **focusToolInputContext**
`
focusToolInputContext(): void
`

Activates input bindings for the selected tool by enabling viewport focus

**Returns** *void*

### **getSelectedToolId**
`
getSelectedToolId(): string | undefined
`

Returns identifier of the selected tool.

**Returns** *string* | *undefined*

### **getSortOrder**
`
getSortOrder(): string[] | undefined
`

Returns the current sort order of tools.

**Returns** *string*[] | *undefined* - Array of tool identifiers in sort order, or undefined if not set

### **removeTool**
`
removeTool(id: string): void
`

Remove an existing tool by id from the tool container

#### **Parameters**
- **id**: *string*
  
  Name of the tool to remove.

**Returns** *void*

### **setSelectedToolId**
`
setSelectedToolId(id: string | undefined): void
`

Selects a tool in the container.

#### **Parameters**
- **id**: *string* | *undefined*
  
  Identifier of the tool

**Returns** *void*

### **setSortOrder**
`
setSortOrder(ids: string[] | undefined): void
`

Sets the sort order for tools in the container.

#### **Parameters**
- **ids**: *string*[] | *undefined*
  
  Array of tool identifiers in the desired order, or undefined to clear

**Returns** *void*
