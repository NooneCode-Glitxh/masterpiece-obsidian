---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/PriorScriptAPI/minecraft/server-1xx/EntityInitializationCause.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# EntityInitializationCause Enumeration (Version 1.x.x)

> [!IMPORTANT]
> This documentation is for an older version of this module. Go to the latest documentation [*here*](../../../scriptapi/minecraft/server/EntityInitializationCause.md).

An enumeration describing initialization cause of an entity.

## Constants
### **Born**
`Born = "Born"`

Case when an entity is created as child of other entity or entities, e.g., cows making a cow or slimes making smaller slimes after dying.
### **Event**
`Event = "Event"`

Case when an entity is created by an event, e.g., a Wandering trader spawning llamas.
### **Loaded**
`Loaded = "Loaded"`

Case when an entity is loaded into the world.
### **Spawned**
`Spawned = "Spawned"`

Case when an entity is naturally spawned in the world.
### **Transformed**
`Transformed = "Transformed"`

Case when an entity is transformed into another entity.
