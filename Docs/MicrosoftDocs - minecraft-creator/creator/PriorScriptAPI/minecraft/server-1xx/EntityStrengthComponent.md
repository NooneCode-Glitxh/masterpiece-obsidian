---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/PriorScriptAPI/minecraft/server-1xx/EntityStrengthComponent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# EntityStrengthComponent Class (Version 1.x.x)

> [!IMPORTANT]
> This documentation is for an older version of this module. Go to the latest documentation [*here*](../../../scriptapi/minecraft/server/EntityStrengthComponent.md).

## Extends
- [*EntityComponent*](EntityComponent.md)

Defines the entity's ability to carry items. An entity with a higher strength would have higher potential carry capacity and more item slots.

## Properties

### **max**
`read-only max: number;`

Maximum strength of this entity, as defined in the entity type definition.

Type: *number*

Notes:
  - This property can throw errors when used.

### **value**
`read-only value: number;`

Current value of the strength component that has been set for entities.

Type: *number*

Notes:
  - This property can throw errors when used.

## Constants

### **componentId**
`static read-only componentId = "minecraft:strength";`

Type: *string*
