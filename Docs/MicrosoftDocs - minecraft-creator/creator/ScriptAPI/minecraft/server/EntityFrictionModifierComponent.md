---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/EntityFrictionModifierComponent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# EntityFrictionModifierComponent Class

## Extends
- [*EntityComponent*](EntityComponent.md)

Defines how much friction affects this entity.

## Properties

### **value**
`read-only value: number;`

Current value of the friction modifier of the associated entity.

Type: *number*

Notes:
  - This property can throw errors when used.

## Constants

### **componentId**
`static read-only componentId = "minecraft:friction_modifier";`

Type: *string*
