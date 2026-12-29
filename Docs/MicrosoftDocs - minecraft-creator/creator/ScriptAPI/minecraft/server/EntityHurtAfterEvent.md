---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/EntityHurtAfterEvent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# EntityHurtAfterEvent Class

Contains information related to an entity getting hurt.

## Properties

### **damage**
`read-only damage: number;`

Describes the amount of damage caused.

Type: *number*

### **damageSource**
`read-only damageSource: EntityDamageSource;`

Source information on the entity that may have applied this damage.

Type: [*EntityDamageSource*](EntityDamageSource.md)

### **hurtEntity**
`read-only hurtEntity: Entity;`

Entity that was hurt.

Type: [*Entity*](Entity.md)
