---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/PriorScriptAPI/minecraft/server-1xx/EntityMovementSwayComponent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# EntityMovementSwayComponent Class (Version 1.x.x)

> [!IMPORTANT]
> This documentation is for an older version of this module. Go to the latest documentation [*here*](../../../scriptapi/minecraft/server/EntityMovementSwayComponent.md).

## Extends
- [*EntityBaseMovementComponent*](EntityBaseMovementComponent.md)

When added, this move control causes the mob to sway side to side giving the impression it is swimming.

## Properties

### **swayAmplitude**
`read-only swayAmplitude: number;`

Amplitude of the sway motion.

Type: *number*

Notes:
  - This property can throw errors when used.

### **swayFrequency**
`read-only swayFrequency: number;`

Amount of sway frequency.

Type: *number*

Notes:
  - This property can throw errors when used.

## Constants

### **componentId**
`static read-only componentId = "minecraft:movement.sway";`

Type: *string*
