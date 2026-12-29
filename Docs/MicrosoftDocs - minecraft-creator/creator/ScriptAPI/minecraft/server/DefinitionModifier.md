---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/DefinitionModifier.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# DefinitionModifier Interface

Contains a set of updates to the component definition state of an entity.

## Properties

### **addedComponentGroups**
`addedComponentGroups: string[];`

Retrieves the list of component groups that will be added via this definition modification.

Type: *string*[]

### **removedComponentGroups**
`removedComponentGroups: string[];`

The list of component groups that will be removed via this definition modification.

Type: *string*[]

::: moniker range="=minecraft-bedrock-experimental"
### **triggers**
`triggers: Trigger[];`

The list of entity definition events that will be fired via this update.

Type: [*Trigger*](Trigger.md)[]

> [!CAUTION]
> This property is still in pre-release.  Its signature may change or it may be removed in future releases.
::: moniker-end
