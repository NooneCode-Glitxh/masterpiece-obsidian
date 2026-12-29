---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/EntityHitEntityAfterEvent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# EntityHitEntityAfterEvent Class

Contains information related to an entity hitting (melee attacking) another entity.

## Properties

### **damagingEntity**
`read-only damagingEntity: Entity;`

Entity that made a hit/melee attack.

Type: [*Entity*](Entity.md)

### **hitEntity**
`read-only hitEntity: Entity;`

Entity that was hit by the attack.

Type: [*Entity*](Entity.md)
