---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/EntityHurtAfterEventOptions.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# EntityHurtAfterEventOptions Interface

Contains optional parameters for registering an entity hurt after event.

## Properties

### **allowedDamageCauses**
`allowedDamageCauses?: EntityDamageCause[];`

If this value is set, this event will only fire for damage causes that match.

Type: [*EntityDamageCause*](EntityDamageCause.md)[]

### **entities**
`entities?: Entity[];`

If this value is set, this event will only fire for entities that match the entities within this collection.

Type: [*Entity*](Entity.md)[]

### **entityFilter**
`entityFilter?: EntityFilter;`

If this value is set, this event will only fire for entities that match.

Type: [*EntityFilter*](EntityFilter.md)

### **entityTypes**
`entityTypes?: string[];`

If this value is set, this event will only fire if the impacted entities' type matches this parameter.

Type: *string*[]
