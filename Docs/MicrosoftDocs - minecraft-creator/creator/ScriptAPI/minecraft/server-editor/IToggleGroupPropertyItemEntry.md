---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/IToggleGroupPropertyItemEntry.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# IToggleGroupPropertyItemEntry Interface

Properties of toggle group property item list entry

## Properties

### **enabled**
`read-only enabled?: boolean;`

Optional enabled state of the entry. If undefined it will be true.

Type: *boolean*

### **icon**
`read-only icon?: string;`

Optional icon of the dropdown entry.

Type: *string*

### **label**
`read-only label?: LocalizedString;`

Localized display text of the entry.

Type: *LocalizedString*

### **tooltip**
`read-only tooltip?: BasicTooltipContent;`

Optional tooltip description text of the entry.

Type: *BasicTooltipContent*

### **value**
`read-only value: number;`

The selectable value of the entry.

Type: *number*
