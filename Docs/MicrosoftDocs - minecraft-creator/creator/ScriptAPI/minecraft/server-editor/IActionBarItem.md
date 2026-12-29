---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/IActionBarItem.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# IActionBarItem Interface

Registered item handle in the Action Bar collection.

## Properties

### **getEnabled**
`getEnabled: () => boolean;`

Returns the current enabled state of the item.

Type: () => *boolean*

### **id**
`read-only id: string;`

Unique identifier of the item.

Type: *string*

### **label**
`read-only label: string;`

Text label of the item.

Type: *string*

### **setEnabled**
`setEnabled: (arg0: boolean) => void;`

Modify enabled state of the item.

Type: (arg0: *boolean*) => *void*
