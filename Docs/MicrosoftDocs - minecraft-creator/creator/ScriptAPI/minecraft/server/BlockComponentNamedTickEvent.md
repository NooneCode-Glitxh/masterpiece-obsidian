---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/BlockComponentNamedTickEvent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# BlockComponentNamedTickEvent Class

## Extends
- [*BlockEvent*](BlockEvent.md)

Contains information regarding a named tick event for a specific block.

## Properties

### **name**
`read-only name: string;`

Name of the named tick event.

Type: *string*

## Methods
- [isMine](#ismine)

### **isMine**
`
isMine(): boolean
`

Checks whether this named tick event was scheduled by this pack.

**Returns** *boolean* - True if this named tick event was scheduled by this pack; otherwise, false.
