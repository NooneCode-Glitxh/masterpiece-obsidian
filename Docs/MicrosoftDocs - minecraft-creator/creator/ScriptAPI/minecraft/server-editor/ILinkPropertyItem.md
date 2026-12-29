---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/ILinkPropertyItem.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# ILinkPropertyItem Interface

## Extends
- *IPropertyItemBase*

A property item which supports Link properties

## Properties

### **value**
`read-only value: Readonly<string>;`

Current value of the property item.

Type: *Readonly<string>*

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
setTooltip(tooltip: LocalizedString | undefined): void
`

Sets tooltip description of the property item.

#### **Parameters**
- **tooltip**: *LocalizedString* | *undefined*

**Returns** *void*
