---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/IPropertyItemBase.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# IPropertyItemBase Interface

Common base for all property items

## Properties

### **enable**
`enable: boolean;`

If the item is enabled in the UI.

Type: *boolean*

### **id**
`read-only id: string;`

Unique ID for the property item.

Type: *string*

### **paneId**
`read-only paneId: string;`

The parent pane id.

Type: *string*

### **typeName**
`read-only typeName: PropertyItemType;`

The type name of the target property.

Type: *PropertyItemType*

### **visible**
`visible: boolean;`

If the item should be visible in the UI.

Type: *boolean*
