---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/PriorScriptAPI/minecraft/server-1xx/EntityPushThroughComponent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# EntityPushThroughComponent Class (Version 1.x.x)

> [!IMPORTANT]
> This documentation is for an older version of this module. Go to the latest documentation [*here*](../../../scriptapi/minecraft/server/EntityPushThroughComponent.md).

## Extends
- [*EntityComponent*](EntityComponent.md)

Sets the distance through which the entity can push through.

## Properties

### **value**
`value: number;`

Value of the push through distances of this entity.

Type: *number*

Notes:
  - This property can't be edited in restricted-execution mode.

## Constants

### **componentId**
`static read-only componentId = "minecraft:push_through";`

Type: *string*
