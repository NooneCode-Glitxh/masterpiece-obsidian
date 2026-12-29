---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/PriorScriptAPI/minecraft/server-1xx/EntityFrictionModifierComponent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# EntityFrictionModifierComponent Class (Version 1.x.x)

> [!IMPORTANT]
> This documentation is for an older version of this module. Go to the latest documentation [*here*](../../../scriptapi/minecraft/server/EntityFrictionModifierComponent.md).

## Extends
- [*EntityComponent*](EntityComponent.md)

Defines how much friction affects this entity.

## Properties

### **value**
`value: number;`

Current value of the friction modifier of the associated entity.

Type: *number*

Notes:
  - This property can't be edited in restricted-execution mode.

## Constants

### **componentId**
`static read-only componentId = "minecraft:friction_modifier";`

Type: *string*
