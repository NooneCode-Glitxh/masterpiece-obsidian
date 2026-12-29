---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/EntityApplyDamageOptions.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# EntityApplyDamageOptions Interface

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
