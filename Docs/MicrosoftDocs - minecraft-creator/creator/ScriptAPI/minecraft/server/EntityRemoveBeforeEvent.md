---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/EntityRemoveBeforeEvent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# EntityRemoveBeforeEvent Class

Data for an event that happens when an entity is being removed from the world (for example, the entity is unloaded because it is not close to players.)

## Properties

### **removedEntity**
`read-only removedEntity: Entity;`

Reference to an entity that is being removed.

Type: [*Entity*](Entity.md)
