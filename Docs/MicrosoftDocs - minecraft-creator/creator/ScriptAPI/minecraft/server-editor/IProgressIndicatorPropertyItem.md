---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/IProgressIndicatorPropertyItem.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# IProgressIndicatorPropertyItem Interface

## Extends
- *IPropertyItemBase*

A property item which supports ProgressIndicator properties

## Properties

### **progress**
`read-only progress: Readonly<number> | undefined;`

Current progress of the property item.

Type: *Readonly<number>* | *undefined*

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

Updates tooltip description of property item.

#### **Parameters**
- **tooltip**: *LocalizedString* | *undefined*
  
  New tooltip.

**Returns** *void*
