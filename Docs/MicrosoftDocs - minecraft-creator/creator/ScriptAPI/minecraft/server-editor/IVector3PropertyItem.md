---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/IVector3PropertyItem.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# IVector3PropertyItem Interface

## Extends
- *IPropertyItemBase*

A property item which supports Vector3 properties

## Properties

### **value**
`read-only value: Readonly<minecraftserver.Vector3>;`

Current value of the property item.

Type: *Readonly<minecraftserver.Vector3>*

## Methods
- [setTitle](#settitle)
- [setTooltip](#settooltip)
- [updateAxisLimits](#updateaxislimits)

### **setTitle**
`
setTitle(title: LocalizedString | undefined): void
`

Updates title of the button.

#### **Parameters**
- **title**: *LocalizedString* | *undefined*
  
  New button title.

**Returns** *void*

### **setTooltip**
`
setTooltip(tooltip: BasicTooltipContent | undefined): void
`

Updates tooltip description of the button.

#### **Parameters**
- **tooltip**: *BasicTooltipContent* | *undefined*
  
  New button tooltip.

**Returns** *void*

### **updateAxisLimits**
`
updateAxisLimits(limits: {
        min?: Partial<minecraftserver.Vector3>;
        max?: Partial<minecraftserver.Vector3>;
    }): void
`

Updates Vector3 limits and clamps the current value.

#### **Parameters**
- **limits**: *{
        min?: Partial<minecraftserver.Vector3>;
        max?: Partial<minecraftserver.Vector3>;
    }*

**Returns** *void*
