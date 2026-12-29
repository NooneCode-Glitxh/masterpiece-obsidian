---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/EntityScaleComponent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# EntityScaleComponent Class

## Extends
- [*EntityComponent*](EntityComponent.md)

Sets the entity's visual size.

## Properties

### **value**
`read-only value: number;`

Current value for the scale property set on entities.

Type: *number*

Notes:
  - This property can throw errors when used.

## Constants

### **componentId**
`static read-only componentId = "minecraft:scale";`

Type: *string*
