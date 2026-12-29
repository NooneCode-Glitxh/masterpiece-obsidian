---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/PriorScriptAPI/minecraft/server-1xx/EntityFlyingSpeedComponent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# EntityFlyingSpeedComponent Class (Version 1.x.x)

> [!IMPORTANT]
> This documentation is for an older version of this module. Go to the latest documentation [*here*](../../../scriptapi/minecraft/server/EntityFlyingSpeedComponent.md).

## Extends
- [*EntityComponent*](EntityComponent.md)

Represents the flying speed of an entity.

## Properties

### **value**
`value: number;`

Current value of the flying speed of the associated entity.

Type: *number*

Notes:
  - This property can't be edited in restricted-execution mode.

## Constants

### **componentId**
`static read-only componentId = "minecraft:flying_speed";`

Type: *string*
