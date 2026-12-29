---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/ItemDyeableComponent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# ItemDyeableComponent Class

## Extends
- [*ItemComponent*](ItemComponent.md)

When present on an item, this item can be dyed.

## Properties

### **color**
`color?: RGB;`

Sets and returns the current color of the item.

Type: [*RGB*](RGB.md)

Notes:
  - This property can't be edited in restricted-execution mode.

### **defaultColor**
`read-only defaultColor?: RGB;`

Returns the default color of the item.

Type: [*RGB*](RGB.md)

Notes:
  - This property can throw errors when used.

## Constants

### **componentId**
`static read-only componentId = "minecraft:dyeable";`

Type: *string*
