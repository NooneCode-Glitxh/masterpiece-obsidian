---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/CustomCommandOrigin.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# CustomCommandOrigin Class

Details about the origins of the command.

## Properties

### **initiator**
`read-only initiator?: Entity;`

If this command was initiated via an NPC, returns the entity that initiated the NPC dialogue.

Type: [*Entity*](Entity.md)

### **sourceBlock**
`read-only sourceBlock?: Block;`

Source block if this command was triggered via a block (e.g., a commandblock.)

Type: [*Block*](Block.md)

### **sourceEntity**
`read-only sourceEntity?: Entity;`

Source entity if this command was triggered by an entity (e.g., a NPC).

Type: [*Entity*](Entity.md)

### **sourceType**
`read-only sourceType: CustomCommandSource;`

Returns the type of source that fired this command.

Type: [*CustomCommandSource*](CustomCommandSource.md)
