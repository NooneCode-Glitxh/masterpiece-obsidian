---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/PriorScriptAPI/minecraft/server-1xx/EntityScaleComponent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# EntityScaleComponent Class (Version 1.x.x)

> [!IMPORTANT]
> This documentation is for an older version of this module. Go to the latest documentation [*here*](../../../scriptapi/minecraft/server/EntityScaleComponent.md).

## Extends
- [*EntityComponent*](EntityComponent.md)

Sets the entity's visual size.

## Properties

### **value**
`value: number;`

Current value for the scale property set on entities.

Type: *number*

Notes:
  - This property can't be edited in restricted-execution mode.

## Constants

### **componentId**
`static read-only componentId = "minecraft:scale";`

Type: *string*
