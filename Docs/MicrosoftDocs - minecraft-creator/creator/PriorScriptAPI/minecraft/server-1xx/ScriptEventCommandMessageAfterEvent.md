---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/PriorScriptAPI/minecraft/server-1xx/ScriptEventCommandMessageAfterEvent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# ScriptEventCommandMessageAfterEvent Class (Version 1.x.x)

> [!IMPORTANT]
> This documentation is for an older version of this module. Go to the latest documentation [*here*](../../../scriptapi/minecraft/server/ScriptEventCommandMessageAfterEvent.md).

Returns additional data about a /scriptevent command invocation.

## Properties

### **id**
`read-only id: string;`

Identifier of this ScriptEvent command message.

Type: *string*

### **initiator**
`read-only initiator?: Entity;`

If this command was initiated via an NPC, returns the entity that initiated the NPC dialogue.

Type: [*Entity*](Entity.md)

### **message**
`read-only message: string;`

Optional additional data passed in with the script event command.

Type: *string*

### **sourceBlock**
`read-only sourceBlock?: Block;`

Source block if this command was triggered via a block (e.g., a commandblock.)

Type: [*Block*](Block.md)

### **sourceEntity**
`read-only sourceEntity?: Entity;`

Source entity if this command was triggered by an entity (e.g., a NPC).

Type: [*Entity*](Entity.md)

### **sourceType**
`read-only sourceType: ScriptEventSource;`

Returns the type of source that fired this command.

Type: [*ScriptEventSource*](ScriptEventSource.md)
