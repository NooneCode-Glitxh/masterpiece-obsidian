---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/EntityColorComponent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# EntityColorComponent Class

## Extends
- [*EntityComponent*](EntityComponent.md)

Defines the entity's color. Only works on certain entities that have predefined color values (e.g., sheep, llama, shulker).

## Properties

### **value**
`value: number;`

Value of this particular color.

Type: *number*

Notes:
  - This property can't be edited in restricted-execution mode.

## Constants

### **componentId**
`static read-only componentId = "minecraft:color";`

Type: *string*
