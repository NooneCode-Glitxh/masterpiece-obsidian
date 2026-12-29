---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/IMenuPropertyItemOptions.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# IMenuPropertyItemOptions Interface

## Extends
- *IPropertyItemOptionsBase*

Optional properties for Menu property item

## Properties

### **onMenuItemClick**
`onMenuItemClick?: (arg0: string) => void;`

Called when a menu item is clicked.

Type: (arg0: *string*) => *void*

### **title**
`title?: LocalizedString;`

Localized title of the property item.

Type: *LocalizedString*

### **tooltip**
`tooltip?: BasicTooltipContent;`

Tooltip description of the property item.

Type: *BasicTooltipContent*
