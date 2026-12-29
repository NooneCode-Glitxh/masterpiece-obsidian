---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/IToggleGroupPropertyItem.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# IToggleGroupPropertyItem Interface

## Extends
- *IPropertyItemBase*

A property item which supports toggle button properties

## Properties

### **value**
`read-only value: number;`

Current selected entry value.

Type: *number*

## Methods
- [getEntryByIndex](#getentrybyindex)
- [getEntryByValue](#getentrybyvalue)
- [setTitle](#settitle)
- [setTooltip](#settooltip)
- [updateEntries](#updateentries)

### **getEntryByIndex**
`
getEntryByIndex(index: number): IToggleGroupPropertyItemEntry | undefined
`

Find a toggle entry at an index in the group.

#### **Parameters**
- **index**: *number*
  
  Index of the toggle entry in the list.

**Returns** *IToggleGroupPropertyItemEntry* | *undefined*

### **getEntryByValue**
`
getEntryByValue(value: number): IToggleGroupPropertyItemEntry | undefined
`

Find a toggle entry with a specific value associated with property item.

#### **Parameters**
- **value**: *number*
  
  Value of the toggle entry in the group.

**Returns** *IToggleGroupPropertyItemEntry* | *undefined*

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
updateEntries(entries: IToggleGroupPropertyItemEntry[], newValue?: number): void
`

Update list of toggle group entries.

#### **Parameters**
- **entries**: *IToggleGroupPropertyItemEntry*[]
  
  New list of updated entries.
- **newValue**?: *number*
  
  New value value to use for the selected toggle button.

**Returns** *void*
