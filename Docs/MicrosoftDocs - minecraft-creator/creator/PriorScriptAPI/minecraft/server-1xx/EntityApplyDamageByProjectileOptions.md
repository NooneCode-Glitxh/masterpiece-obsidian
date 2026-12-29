---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/PriorScriptAPI/minecraft/server-1xx/EntityApplyDamageByProjectileOptions.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# EntityApplyDamageByProjectileOptions Interface (Version 1.x.x)

> [!IMPORTANT]
> This documentation is for an older version of this module. Go to the latest documentation [*here*](../../../scriptapi/minecraft/server/EntityApplyDamageByProjectileOptions.md).

Additional options for when damage has been applied via a projectile.

## Properties

### **damagingEntity**
`damagingEntity?: Entity;`

Optional entity that fired the projectile. 

Type: [*Entity*](Entity.md)

### **damagingProjectile**
`damagingProjectile: Entity;`

Projectile that caused damage.

Type: [*Entity*](Entity.md)
