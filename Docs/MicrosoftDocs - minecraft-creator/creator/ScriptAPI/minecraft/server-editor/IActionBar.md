---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/IActionBar.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# IActionBar Interface

Manager for IActionBarItem objects.

## Methods
- [registerItem](#registeritem)
- [unregisterItem](#unregisteritem)

### **registerItem**
`
registerItem(id: string, action: RegisteredAction<NoArgsAction>, props: IActionBarItemCreationParams): IActionBarItem
`

Add a new action bar item to the collection.

#### **Parameters**
- **id**: *string*
  
  Unique item identifier.
- **action**: *RegisteredAction<NoArgsAction>*
  
  Action to be invoked.
- **props**: *IActionBarItemCreationParams*
  
  Configuration for the item to create.

**Returns** *IActionBarItem*

### **unregisterItem**
`
unregisterItem(id: string): void
`

Remove an action item from the collection.

#### **Parameters**
- **id**: *string*
  
  Unique item identifier.

**Returns** *void*
