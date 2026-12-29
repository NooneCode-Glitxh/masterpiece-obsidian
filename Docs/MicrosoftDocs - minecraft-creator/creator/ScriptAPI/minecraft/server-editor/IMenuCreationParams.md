---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/IMenuCreationParams.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# IMenuCreationParams Interface

Properties required to create a Menu

## Properties

### **checked**
`checked?: boolean;`

Whether the menu should show a checkmark

Type: *boolean*

### **enabled**
`enabled?: boolean;`

Whether the menu should be enabled or disabled

Type: *boolean*

### **icon**
`icon?: string;`

Whether the menu should have an icon.

Type: *string*

### **label**
`label: string;`

Localized display text of the menu

Type: *string*

### **sortIndex**
`sortIndex?: number;`

Determines the order of the menu item among its siblings.

Type: *number*

### **tooltip**
`tooltip?: string;`

Whether the menu should have a tooltip.

Type: *string*

### **uniqueId**
`uniqueId?: string;`

Custom unique identifier that will replace random id

Type: *string*
