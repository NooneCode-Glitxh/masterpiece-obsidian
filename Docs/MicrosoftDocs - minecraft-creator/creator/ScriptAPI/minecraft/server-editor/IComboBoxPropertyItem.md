---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/IComboBoxPropertyItem.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# IComboBoxPropertyItem Interface

## Extends
- *IPropertyItemBase*

A property item which supports Combo Box properties

## Properties

### **value**
`read-only value: string;`

Current value of the property item.

Type: *string*

## Methods
- [setTitle](#settitle)
- [setTooltip](#settooltip)
- [updateEntries](#updateentries)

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
updateEntries(entries: IComboBoxPropertyItemEntry[] | undefined, newValue?: string): void
`

Update list of combo box entries.

#### **Parameters**
- **entries**: *IComboBoxPropertyItemEntry*[] | *undefined*
  
  New list of updated entries.
- **newValue**?: *string*
  
  New value to use for the combo box.

**Returns** *void*
