---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/EntityHurtBeforeEvent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# EntityHurtBeforeEvent Class

Contains information related to an entity that will be hurt.

## Properties

### **cancel**
`cancel: boolean;`

Type: *boolean*

### **damage**
`damage: number;`

Describes the amount of damage that will be caused.

Type: *number*

### **damageSource**
`read-only damageSource: EntityDamageSource;`

Source information on the entity that may have applied this damage.

Type: [*EntityDamageSource*](EntityDamageSource.md)

### **hurtEntity**
`read-only hurtEntity: Entity;`

Entity that will be hurt.

Type: [*Entity*](Entity.md)
