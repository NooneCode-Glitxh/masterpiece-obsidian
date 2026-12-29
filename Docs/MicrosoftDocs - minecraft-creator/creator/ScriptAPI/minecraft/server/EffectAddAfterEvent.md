---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/EffectAddAfterEvent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# EffectAddAfterEvent Class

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
