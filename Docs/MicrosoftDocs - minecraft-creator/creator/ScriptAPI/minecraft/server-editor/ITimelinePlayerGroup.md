---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/ITimelinePlayerGroup.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# ITimelinePlayerGroup Interface

A group entry shown in a Timeline Player's group dropdown

## Properties

### **id**
`id: string;`

Unique identifier for the group.

Type: *string*

### **name**
`name: LocalizedString;`

Localized display name shown in the dropdown.

Type: *LocalizedString*

### **tooltip**
`tooltip?: LocalizedString;`

Optional localized tooltip shown when hovering over the dropdown entry.

Type: *LocalizedString*
