---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/IListPaneSlotOptions.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# IListPaneSlotOptions Interface

List Pane slot optional properties

## Properties

### **categories**
`categories?: Record<string, string>;`

Values associated with list pane category IDs.

Type: *Record<string, string>*

### **creationTime**
`creationTime?: number;`

Creation time used by the built-in creation-time sort options.

Type: *number*

### **modifiedTime**
`modifiedTime?: number;`

Modified time used by the built-in modified-time sort options.

Type: *number*

### **tags**
`tags?: string[];`

List of tags associated with the slot.

Type: *string*[]

### **title**
`title?: LocalizedString;`

Localized title of the slot.

Type: *LocalizedString*

### **uniqueId**
`uniqueId?: string;`

Unique identifier to use for the slot.

Type: *string*

### **userData**
`userData?: unknown;`

Optional user data that can be associated with a slot.

Type: *unknown*
