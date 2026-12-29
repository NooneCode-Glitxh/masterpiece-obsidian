---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/EntityHealAfterEvent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# EntityHealAfterEvent Class

Contains information related to an entity having been healed.

## Properties

### **healedEntity**
`read-only healedEntity: Entity;`

Entity that was healed.

Type: [*Entity*](Entity.md)

### **healing**
`read-only healing: number;`

Describes the amount of healing.

Type: *number*

### **healSource**
`read-only healSource: EntityHealSource;`

Information on the source of healing.

Type: [*EntityHealSource*](EntityHealSource.md)
