---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-admin/AllowListEntry.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# AllowListEntry Interface

Represents an entry in the allow list.

## Properties

### **ignoresPlayerLimit**
`ignoresPlayerLimit: boolean;`

Allows the player onto the server even when the server is at the player limit.

Type: *boolean*

### **name**
`name?: string;`

The player's name.

Type: *string*

### **xuid**
`xuid?: string;`

The player's xuid.

Type: *string*
