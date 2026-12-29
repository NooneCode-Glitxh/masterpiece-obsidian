---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/IDropdownPropertyItem.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# IDropdownPropertyItem Interface

## Extends
- *IPropertyItemBase*

A property item which supports Dropdown properties

## Properties

### **value**
`read-only value: number;`

Current selected entry value of the property item list.

Type: *number*

## Methods
- [getEntryByIndex](#getentrybyindex)
- [getEntryByValue](#getentrybyvalue)
- [setTitle](#settitle)
- [setTooltip](#settooltip)
- [updateEntries](#updateentries)

### **getEntryByIndex**
`
getEntryByIndex(index: number): IDropdownPropertyItemEntry | undefined
`

Find a dropdown entry at an index in the dropdown list.

#### **Parameters**
- **index**: *number*
  
  Index of the dropdown entry in the list.

**Returns** *IDropdownPropertyItemEntry* | *undefined*

### **getEntryByValue**
`
getEntryByValue(value: number): IDropdownPropertyItemEntry | undefined
`

Find a dropdown entry with a specific value associated with property item.

#### **Parameters**
- **value**: *number*
  
  Value of the dropdown entry in the list.

**Returns** *IDropdownPropertyItemEntry* | *undefined*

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

Updates tooltip of the property item.

#### **Parameters**
- **tooltip**: *BasicTooltipContent* | *undefined*
  
  New tooltip.

**Returns** *void*

### **updateEntries**
`
updateEntries(entries: IDropdownPropertyItemEntry[], newValue?: number): void
`

Update list of dropdown entries.

#### **Parameters**
- **entries**: *IDropdownPropertyItemEntry*[]
  
  New list of updated entries.
- **newValue**?: *number*
  
  New value value to use for the dropdown.

**Returns** *void*
