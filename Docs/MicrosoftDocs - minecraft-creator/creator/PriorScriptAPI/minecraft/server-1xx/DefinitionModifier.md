---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/PriorScriptAPI/minecraft/server-1xx/DefinitionModifier.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# DefinitionModifier Interface (Version 1.x.x)

> [!IMPORTANT]
> This documentation is for an older version of this module. Go to the latest documentation [*here*](../../../scriptapi/minecraft/server/DefinitionModifier.md).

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
