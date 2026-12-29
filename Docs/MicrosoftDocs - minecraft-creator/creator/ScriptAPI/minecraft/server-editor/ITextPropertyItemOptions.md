---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/ITextPropertyItemOptions.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# ITextPropertyItemOptions Interface

## Extends
- *IPropertyItemOptionsBase*

Optional properties for Text property item

## Properties

### **alignment**
`alignment?: LayoutAlignment;`

Determines alignment of the text. If undefined, it will default to left aligned.

Type: *LayoutAlignment*

### **border**
`border?: boolean;`

Adds a border around the text. If undefined, it will default to true.

Type: *boolean*

### **title**
`title?: LocalizedString;`

Localized title of the text item.

Type: *LocalizedString*

### **tooltip**
`tooltip?: BasicTooltipContent;`

Tooltip description of the property item.

Type: *BasicTooltipContent*
