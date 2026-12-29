---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/PriorScriptAPI/minecraft/server-1xx/EntityColor2Component.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# EntityColor2Component Class (Version 1.x.x)

> [!IMPORTANT]
> This documentation is for an older version of this module. Go to the latest documentation [*here*](../../../scriptapi/minecraft/server/EntityColor2Component.md).

## Extends
- [*EntityComponent*](EntityComponent.md)

Defines the entity's secondary color. Only works on certain entities that have secondary predefined color values (e.g., tropical fish).

## Properties

### **value**
`read-only value: PaletteColor;`

Value of this particular color.

Type: [*PaletteColor*](PaletteColor.md)

Notes:
  - This property can throw errors when used.

## Constants

### **componentId**
`static read-only componentId = "minecraft:color2";`

Type: *string*
