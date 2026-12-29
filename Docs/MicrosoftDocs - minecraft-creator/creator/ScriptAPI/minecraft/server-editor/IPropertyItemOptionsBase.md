---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/IPropertyItemOptionsBase.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# IPropertyItemOptionsBase Interface

Common optional properties for property items

## Properties

### **enable**
`enable?: boolean;`

Initial enabled state of property item. If undefined, it will default to true.

Type: *boolean*

### **style**
`style?: PaneItemStyle;`

Optional styling overrides for the item.

Type: *PaneItemStyle*

### **visible**
`visible?: boolean;`

Initial visibility state of property item. If undefined, it will default to true.

Type: *boolean*
