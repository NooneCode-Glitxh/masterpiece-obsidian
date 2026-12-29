---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/IDropdownPropertyItemEntry.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# IDropdownPropertyItemEntry Interface

Properties of dropdown property item menu entry

## Properties

### **imageData**
`read-only imageData?: ImageResourceData;`

Optional image of the dropdown entry.

Type: *ImageResourceData*

### **label**
`read-only label: string;`

Localized display text of the entry.

Type: *string*

### **value**
`read-only value: number;`

The selectable value of the entry.

Type: *number*
