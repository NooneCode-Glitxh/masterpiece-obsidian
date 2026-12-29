---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/ISubPaneHeaderItem.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# ISubPaneHeaderItem Interface

## Extends
- *IPropertyItemBase*

Common base for the dynamic widgets of a sub pane header.

## Methods
- [setTooltip](#settooltip)

### **setTooltip**
`
setTooltip(tooltip: BasicTooltipContent | undefined): void
`

Updates the tooltip of the header item.

#### **Parameters**
- **tooltip**: *BasicTooltipContent* | *undefined*
  
  New tooltip.

**Returns** *void*
