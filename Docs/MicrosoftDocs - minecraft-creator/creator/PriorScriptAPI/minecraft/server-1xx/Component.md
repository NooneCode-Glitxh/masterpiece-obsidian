---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/PriorScriptAPI/minecraft/server-1xx/Component.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# Component Class (Version 1.x.x)

> [!IMPORTANT]
> This documentation is for an older version of this module. Go to the latest documentation [*here*](../../../scriptapi/minecraft/server/Component.md).

## Classes that extend Component
- [*BlockComponent*](BlockComponent.md)
- [*EntityComponent*](EntityComponent.md)
- [*ItemComponent*](ItemComponent.md)

Base class for downstream Component implementations.

## Properties

### **typeId**
`read-only typeId: string;`

Identifier of the component.

Type: *string*

## Methods
- [isValid](#isvalid)

### **isValid**
`
isValid(): boolean
`

Returns whether the component is valid. A component is considered valid if its owner is valid, in addition to any addition to any additional validation required by the component.

**Returns** *boolean* - Whether the component is valid.

> [!CAUTION]
> This function is deprecated and will be removed in 2.0.0.
