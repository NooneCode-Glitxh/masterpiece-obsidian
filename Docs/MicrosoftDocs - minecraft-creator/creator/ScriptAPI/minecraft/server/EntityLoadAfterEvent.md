---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/EntityLoadAfterEvent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# EntityLoadAfterEvent Class

Contains data related to an entity loaded within the world. This could happen when an unloaded chunk is reloaded, or when an entity changes dimensions.

## Properties

### **entity**
`entity: Entity;`

Entity that was loaded.

Type: [*Entity*](Entity.md)

Notes:
  - This property can't be edited in restricted-execution mode.
