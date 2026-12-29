---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/IColorPickerPropertyItem.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# IColorPickerPropertyItem Interface

## Extends
- *IPropertyItemBase*

A property item which supports Color Picker properties

## Properties

### **value**
`read-only value: minecraftserver.RGBA;`

Current value of the property item.

Type: *minecraftserver.RGBA*

## Methods
- [setTitle](#settitle)
- [setTooltip](#settooltip)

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
setTooltip(tooltip: LocalizedString | undefined): void
`

Updates tooltip of the property item.

#### **Parameters**
- **tooltip**: *LocalizedString* | *undefined*
  
  New tooltip.

**Returns** *void*
