---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/BlockMapColorComponent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# BlockMapColorComponent Class

## Extends
- [*BlockComponent*](BlockComponent.md)

Represents the color of a block when displayed on a map.

## Properties

### **color**
`read-only color: RGBA;`

Base map color defined for that block.

Type: [*RGBA*](RGBA.md)

Notes:
  - This property can throw errors when used.

### **tintedColor**
`read-only tintedColor: RGBA;`

Returns the base color multiplied to the evaluated tint at the given position.

Type: [*RGBA*](RGBA.md)

### **tintMethod**
`read-only tintMethod: TintMethod;`

Type of tint applied to the color.

Type: [*TintMethod*](TintMethod.md)

Notes:
  - This property can throw errors when used.

## Constants

### **componentId**
`static read-only componentId = "minecraft:map_color";`

Type: *string*
