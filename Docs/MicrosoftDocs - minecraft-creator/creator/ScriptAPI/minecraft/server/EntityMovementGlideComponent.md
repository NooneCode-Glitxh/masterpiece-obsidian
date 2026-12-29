---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/EntityMovementGlideComponent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# EntityMovementGlideComponent Class

## Extends
- [*EntityBaseMovementComponent*](EntityBaseMovementComponent.md)

When added, this movement control allows the mob to glide.

## Properties

### **speedWhenTurning**
`read-only speedWhenTurning: number;`

Speed in effect when the entity is turning.

Type: *number*

Notes:
  - This property can throw errors when used.

### **startSpeed**
`read-only startSpeed: number;`

Start speed during a glide.

Type: *number*

Notes:
  - This property can throw errors when used.

## Constants

### **componentId**
`static read-only componentId = "minecraft:movement.glide";`

Type: *string*
