---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/PriorScriptAPI/minecraft/server-1xx/EntityRemoveBeforeEvent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# EntityRemoveBeforeEvent Class (Version 1.x.x)

> [!IMPORTANT]
> This documentation is for an older version of this module. Go to the latest documentation [*here*](../../../scriptapi/minecraft/server/EntityRemoveBeforeEvent.md).

Data for an event that happens when an entity is being removed from the world (for example, the entity is unloaded because it is not close to players.)

## Properties

### **removedEntity**
`read-only removedEntity: Entity;`

Reference to an entity that is being removed.

Type: [*Entity*](Entity.md)
