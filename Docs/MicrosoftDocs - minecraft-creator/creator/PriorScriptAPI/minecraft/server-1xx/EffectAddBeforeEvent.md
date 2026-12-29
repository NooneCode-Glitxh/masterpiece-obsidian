---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/PriorScriptAPI/minecraft/server-1xx/EffectAddBeforeEvent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# EffectAddBeforeEvent Class (Version 1.x.x)

> [!IMPORTANT]
> This documentation is for an older version of this module. Go to the latest documentation [*here*](../../../scriptapi/minecraft/server/EffectAddBeforeEvent.md).

Contains information related to changes to an effect - like poison - being added to an entity.

## Properties

### **cancel**
`cancel: boolean;`

When set to true will cancel the event.

Type: *boolean*

### **duration**
`duration: number;`

Effect duration.

Type: *number*

### **effectType**
`read-only effectType: string;`

The type of the effect that is being added.

Type: *string*

### **entity**
`read-only entity: Entity;`

Entity that the effect is being added to.

Type: [*Entity*](Entity.md)
