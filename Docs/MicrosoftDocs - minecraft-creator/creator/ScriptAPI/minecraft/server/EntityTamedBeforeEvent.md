---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/EntityTamedBeforeEvent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# EntityTamedBeforeEvent Class

Contains information regarding an event before an entity is tamed.

## Properties

### **cancel**
`cancel: boolean;`

When set to true will cancel the event.

Type: *boolean*

### **entity**
`read-only entity: Entity;`

The entity that is being tamed.

Type: [*Entity*](Entity.md)

### **tamingEntity**
`read-only tamingEntity: Entity;`

The entity that is attempting to tame the entity.

Type: [*Entity*](Entity.md)
