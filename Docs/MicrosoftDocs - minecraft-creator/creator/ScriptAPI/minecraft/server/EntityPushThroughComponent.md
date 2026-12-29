---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/EntityPushThroughComponent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# EntityPushThroughComponent Class

## Extends
- [*EntityComponent*](EntityComponent.md)

Sets the distance through which the entity can push through.

## Properties

### **value**
`read-only value: number;`

Value of the push through distances of this entity.

Type: *number*

Notes:
  - This property can throw errors when used.

## Constants

### **componentId**
`static read-only componentId = "minecraft:push_through";`

Type: *string*
