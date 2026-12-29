---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/PriorScriptAPI/minecraft/server-1xx/EffectTypes.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# EffectTypes Class (Version 1.x.x)

> [!IMPORTANT]
> This documentation is for an older version of this module. Go to the latest documentation [*here*](../../../scriptapi/minecraft/server/EffectTypes.md).

Represents a type of effect - like poison - that can be applied to an entity.

## Methods
- [get](#get)
- [getAll](#getall)

### **get**
`
static get(identifier: string): EffectType | undefined
`

Effect type for the given identifier.

#### **Parameters**
- **identifier**: *string*
  
  The identifier for the effect.

**Returns** [*EffectType*](EffectType.md) | *undefined* - Effect type for the given identifier or undefined if the effect does not exist.

### **getAll**
`
static getAll(): EffectType[]
`

Gets all effects.

**Returns** [*EffectType*](EffectType.md)[] - A list of all effects.
