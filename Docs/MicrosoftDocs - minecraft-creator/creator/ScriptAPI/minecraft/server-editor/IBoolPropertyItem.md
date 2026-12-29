---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/IBoolPropertyItem.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# IBoolPropertyItem Interface

## Extends
- *IPropertyItemBase*

A property item which supports boolean properties

## Properties

### **value**
`read-only value: boolean;`

Current value of the property item.

Type: *boolean*

## Methods
- [setTitle](#settitle)
- [setTooltip](#settooltip)

### **setTitle**
`
setTitle(title: LocalizedString | undefined): void
`

Sets title of the property item.

#### **Parameters**
- **title**: *LocalizedString* | *undefined*

**Returns** *void*

### **setTooltip**
`
setTooltip(tooltip: BasicTooltipContent | undefined): void
`

Sets tooltip description of the property item.

#### **Parameters**
- **tooltip**: *BasicTooltipContent* | *undefined*

**Returns** *void*
