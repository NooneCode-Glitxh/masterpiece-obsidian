---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/PriorScriptAPI/minecraft/server-1xx/EntityRemoveAfterEvent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# EntityRemoveAfterEvent Class (Version 1.x.x)

> [!IMPORTANT]
> This documentation is for an older version of this module. Go to the latest documentation [*here*](../../../scriptapi/minecraft/server/EntityRemoveAfterEvent.md).

Data for an event that happens when an entity is removed from the world (for example, the entity is unloaded because it is not close to players.)

## Properties

### **removedEntityId**
`read-only removedEntityId: string;`

Id of the entity that was removed.

Type: *string*

### **typeId**
`read-only typeId: string;`

Identifier of the type of the entity removed - for example, 'minecraft:skeleton'.

Type: *string*
