---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/EntityHealEventOptions.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# EntityHealEventOptions Interface

Contains optional parameters for registering an entity heal event.

## Properties

### **allowedHealCauses**
`allowedHealCauses?: EntityHealCause[];`

If this value is set, this event will only fire for healing causes that match.

Type: [*EntityHealCause*](EntityHealCause.md)[]

### **entityFilter**
`entityFilter?: EntityFilter;`

If this value is set, this event will only fire for entities that match.

Type: [*EntityFilter*](EntityFilter.md)
