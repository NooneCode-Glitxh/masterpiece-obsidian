---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/IMenuContainer.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# IMenuContainer Interface

Manager and container for IMenu objects

## Methods
- [createMenu](#createmenu)
- [getMenu](#getmenu)

### **createMenu**
`
createMenu(props: IMenuCreationParams): IMenu
`

Create a top level item in the container.

#### **Parameters**
- **props**: *IMenuCreationParams*
  
  Configuration for the menu to create

**Returns** *IMenu*

### **getMenu**
`
getMenu(id: string): Promise<IMenu>
`

Search for a menu item, if it's not found defer it to next tick.

#### **Parameters**
- **id**: *string*
  
  Menu identifier

**Returns** *Promise<IMenu>*
