---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/IMenuPropertyItem.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# IMenuPropertyItem Interface

## Extends
- *IPropertyItemBase*

A property item which supports Menu properties

## Methods
- [addEntry](#addentry)
- [getEntries](#getentries)
- [getMenu](#getmenu)
- [removeEntry](#removeentry)
- [setTitle](#settitle)
- [setTooltip](#settooltip)

### **addEntry**
`
addEntry(props: IMenuCreationParams, action?: RegisteredAction<NoArgsAction>): IMenu
`

Adds a new menu item entry to property item

#### **Parameters**
- **props**: *IMenuCreationParams*
  
  Menu creation parameters
- **action**?: *RegisteredAction<NoArgsAction>*
  
  Optional action to trigger on menu click

**Returns** *IMenu*

### **getEntries**
`
getEntries(): IMenu[]
`

**Returns** *IMenu*[] - All first level menu entries

### **getMenu**
`
getMenu(menuId: string): IMenu | undefined
`

Find the menu item recursively if it exists

#### **Parameters**
- **menuId**: *string*
  
  Identifier of the menu.

**Returns** *IMenu* | *undefined*

### **removeEntry**
`
removeEntry(menuId: string): void
`

Removed the menu item entry if the id is found

#### **Parameters**
- **menuId**: *string*
  
  Menu id to remove

**Returns** *void*

### **setTitle**
`
setTitle(title: LocalizedString | undefined): void
`

Updates title of the property item.

#### **Parameters**
- **title**: *LocalizedString* | *undefined*
  
  New title.

**Returns** *void*

### **setTooltip**
`
setTooltip(tooltip: BasicTooltipContent | undefined): void
`

Updates tooltip description of property item.

#### **Parameters**
- **tooltip**: *BasicTooltipContent* | *undefined*
  
  New tooltip.

**Returns** *void*
