---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/EntityDataDrivenTriggerEventOptions.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# EntityDataDrivenTriggerEventOptions Interface

Specifies additional filters that are used in registering a data driven trigger event for entities.

## Properties

### **entities**
`entities?: Entity[];`

If this value is set, this event will only fire for entities that match the entities within this collection.

Type: [*Entity*](Entity.md)[]

### **entityTypes**
`entityTypes?: string[];`

If this value is set, this event will only fire if the impacted entities' type matches this parameter.

Type: *string*[]

### **eventTypes**
`eventTypes?: string[];`

If this value is set, this event will only fire if the impacted triggered event matches one of the events listed in this parameter.

Type: *string*[]
