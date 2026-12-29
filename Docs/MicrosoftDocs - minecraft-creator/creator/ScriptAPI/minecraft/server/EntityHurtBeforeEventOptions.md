---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/EntityHurtBeforeEventOptions.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# EntityHurtBeforeEventOptions Interface

Contains optional parameters for registering an entity hurt before event.

## Properties

### **allowedDamageCauses**
`allowedDamageCauses?: EntityDamageCause[];`

If this value is set, this event will only fire for damage causes that match.

Type: [*EntityDamageCause*](EntityDamageCause.md)[]

### **entityFilter**
`entityFilter?: EntityFilter;`

If this value is set, this event will only fire for entities that match.

Type: [*EntityFilter*](EntityFilter.md)
