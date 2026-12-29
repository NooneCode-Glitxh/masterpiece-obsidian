---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/EntityDieAfterEvent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# EntityDieAfterEvent Class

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
