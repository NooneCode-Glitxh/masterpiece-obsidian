---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/PriorScriptAPI/minecraft/server-1xx/EntityGroundOffsetComponent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# EntityGroundOffsetComponent Class (Version 1.x.x)

> [!IMPORTANT]
> This documentation is for an older version of this module.

> [!CAUTION]
> This class is deprecated and will be removed in 2.0.0.

## Extends
- [*EntityComponent*](EntityComponent.md)

Sets the offset from the ground that the entity is actually at.

## Properties

### **value**
`value: number;`

Value of this particular ground offset. Note that this value is effectively read only; setting the ground offset value will not have an impact on the related entity.

Type: *number*

> [!CAUTION]
> This property is deprecated and will be removed in 2.0.0.

Notes:
  - This property can't be edited in restricted-execution mode.

## Constants

### **componentId**
`static read-only componentId = "minecraft:ground_offset";`

Type: *string*

> [!CAUTION]
> This property is deprecated and will be removed in 2.0.0.
