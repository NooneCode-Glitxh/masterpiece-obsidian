---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/IStatusBar.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# IStatusBar Interface

Manager and container for IStatusBarItem objects

## Methods
- [registerItem](#registeritem)
- [unregisterItem](#unregisteritem)

### **registerItem**
`
registerItem(id: string, props: IStatusBarItemCreationParams): IStatusBarItem
`

Register a status bar item.

#### **Parameters**
- **id**: *string*
  
  Unique item identifier.
- **props**: *IStatusBarItemCreationParams*
  
  Configuration for the item to create.

**Returns** *IStatusBarItem*

### **unregisterItem**
`
unregisterItem(id: string): void
`

Remove a status bar item from the collection.

#### **Parameters**
- **id**: *string*
  
  Unique item identifier.

**Returns** *void*
