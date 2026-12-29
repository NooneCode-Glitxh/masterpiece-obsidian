---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/ITextPropertyItem.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# ITextPropertyItem Interface

## Extends
- *IPropertyItemBase*

A property item which supports Text properties

## Properties

### **value**
`read-only value: Readonly<LocalizedString>;`

Current value of the property item.

Type: *Readonly<LocalizedString>*

## Methods
- [setAlignment](#setalignment)
- [setTitle](#settitle)
- [setTooltip](#settooltip)

### **setAlignment**
`
setAlignment(alignment: LayoutAlignment): void
`

Gets layout alignment of the property item.

#### **Parameters**
- **alignment**: *LayoutAlignment*

**Returns** *void*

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

Updates tooltip description of property item.

#### **Parameters**
- **tooltip**: *BasicTooltipContent* | *undefined*
  
  New tooltip.

**Returns** *void*
