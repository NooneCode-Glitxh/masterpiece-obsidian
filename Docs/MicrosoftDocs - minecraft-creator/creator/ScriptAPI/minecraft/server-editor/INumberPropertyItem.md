---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/INumberPropertyItem.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# INumberPropertyItem Interface

## Extends
- *IPropertyItemBase*

A property item which supports Number properties

## Properties

### **value**
`read-only value: Readonly<number>;`

Current value of the property item.

Type: *Readonly<number>*

## Methods
- [setTitle](#settitle)
- [setTooltip](#settooltip)
- [updateLimits](#updatelimits)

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

### **updateLimits**
`
updateLimits(limits: {
        min?: number;
        max?: number;
    }): void
`

Updates number limits and clamps the current value.

#### **Parameters**
- **limits**: *{
        min?: number;
        max?: number;
    }*

**Returns** *void*
