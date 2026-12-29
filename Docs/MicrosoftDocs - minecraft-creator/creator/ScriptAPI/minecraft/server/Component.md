---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/Component.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# Component Class

## Classes that extend Component
- [*BlockComponent*](BlockComponent.md)
- [*EntityComponent*](EntityComponent.md)
- [*ItemComponent*](ItemComponent.md)

Base class for downstream Component implementations.

## Properties

### **isValid**
`read-only isValid: boolean;`

Returns whether the component is valid. A component is considered valid if its owner is valid, in addition to any addition to any additional validation required by the component.

Type: *boolean*

### **typeId**
`read-only typeId: string;`

Identifier of the component.

Type: *string*
