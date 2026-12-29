---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/PriorScriptAPI/minecraft/server-1xx/EntityApplyDamageOptions.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# EntityApplyDamageOptions Interface (Version 1.x.x)

> [!IMPORTANT]
> This documentation is for an older version of this module. Go to the latest documentation [*here*](../../../scriptapi/minecraft/server/EntityApplyDamageOptions.md).

Additional descriptions and metadata for a damage event.

## Properties

### **cause**
`cause: EntityDamageCause;`

Underlying cause of the damage.

Type: [*EntityDamageCause*](EntityDamageCause.md)

### **damagingEntity**
`damagingEntity?: Entity;`

Optional entity that caused the damage.

Type: [*Entity*](Entity.md)
