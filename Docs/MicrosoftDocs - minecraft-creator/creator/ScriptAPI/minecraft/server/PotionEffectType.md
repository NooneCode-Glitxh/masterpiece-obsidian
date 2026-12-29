---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/PotionEffectType.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# PotionEffectType Class

Represents a type of potion effect - like healing or leaping.

## Properties

### **durationTicks**
`read-only durationTicks?: number;`

Duration of the effect when applied to an entity in ticks. Undefined means the effect does not expire.

Type: *number*

Notes:
  - This property can throw errors when used.
    - Throws [*@minecraft/common.EngineError*](../../../scriptapi/minecraft/common/EngineError.md)

### **id**
`read-only id: string;`

Type: *string*
