---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/PriorScriptAPI/minecraft/server-1xx/EntityDieAfterEvent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# EntityDieAfterEvent Class (Version 1.x.x)

> [!IMPORTANT]
> This documentation is for an older version of this module. Go to the latest documentation [*here*](../../../scriptapi/minecraft/server/EntityDieAfterEvent.md).

Contains data related to the death of an entity in the game.

## Properties

### **damageSource**
`read-only damageSource: EntityDamageSource;`

If specified, provides more information on the source of damage that caused the death of this entity.

Type: [*EntityDamageSource*](EntityDamageSource.md)

### **deadEntity**
`read-only deadEntity: Entity;`

Now-dead entity object.

Type: [*Entity*](Entity.md)
