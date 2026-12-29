---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/PriorScriptAPI/minecraft/server-1xx/EffectAddAfterEvent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# EffectAddAfterEvent Class (Version 1.x.x)

> [!IMPORTANT]
> This documentation is for an older version of this module. Go to the latest documentation [*here*](../../../scriptapi/minecraft/server/EffectAddAfterEvent.md).

Contains information related to changes to an effect - like poison - being added to an entity.

## Properties

### **effect**
`read-only effect: Effect;`

Additional properties and details of the effect.

Type: [*Effect*](Effect.md)

### **entity**
`read-only entity: Entity;`

Entity that the effect is being added to.

Type: [*Entity*](Entity.md)
