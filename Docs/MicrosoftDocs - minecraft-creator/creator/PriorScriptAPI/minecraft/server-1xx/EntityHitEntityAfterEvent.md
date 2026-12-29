---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/PriorScriptAPI/minecraft/server-1xx/EntityHitEntityAfterEvent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# EntityHitEntityAfterEvent Class (Version 1.x.x)

> [!IMPORTANT]
> This documentation is for an older version of this module. Go to the latest documentation [*here*](../../../scriptapi/minecraft/server/EntityHitEntityAfterEvent.md).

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
