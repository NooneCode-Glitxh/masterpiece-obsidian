---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/IButtonPropertyItem.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# IButtonPropertyItem Interface

## Extends
- *IPropertyItemBase*

A property item which supports Button properties

## Methods
- [replaceAction](#replaceaction)
- [setIcon](#seticon)
- [setTitle](#settitle)
- [setTooltip](#settooltip)

### **replaceAction**
`
replaceAction(action: RegisteredAction<NoArgsAction>): void
`

Replace action assigned to the button.

#### **Parameters**
- **action**: *RegisteredAction<NoArgsAction>*
  
  New action to replace the existing with.

**Returns** *void*

### **setIcon**
`
setIcon(icon: string | undefined): void
`

Updates icon of the button.

#### **Parameters**
- **icon**: *string* | *undefined*
  
  New button icon.

**Returns** *void*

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
