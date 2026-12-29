---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/EntityHealBeforeEvent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# EntityHealBeforeEvent Class

Contains information related to an entity that will be healed.

## Properties

### **cancel**
`cancel: boolean;`

Type: *boolean*

### **healedEntity**
`read-only healedEntity: Entity;`

Entity that will be healed.

Type: [*Entity*](Entity.md)

### **healing**
`healing: number;`

Describes the amount of healing.

Type: *number*

### **healSource**
`read-only healSource: EntityHealSource;`

Information on the source of healing.

Type: [*EntityHealSource*](EntityHealSource.md)
