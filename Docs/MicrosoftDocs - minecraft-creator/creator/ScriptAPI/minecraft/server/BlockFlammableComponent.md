---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/BlockFlammableComponent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# BlockFlammableComponent Class

> [!CAUTION]
> This class is still in pre-release.  Its signature may change or it may be removed in future releases.

## Extends
- [*BlockComponent*](BlockComponent.md)

Represents the flammable properties of a block.

## Properties

### **catchChanceModifier**
`read-only catchChanceModifier: number;`

A modifier affecting the chance that this block will catch flame when next to a fire.

Type: *number*

### **destroyChanceModifier**
`read-only destroyChanceModifier: number;`

A modifier affecting the chance that this block will be destroyed by flames when on fire.

Type: *number*

### **infiniteBurning**
`read-only infiniteBurning: boolean;`

Whether the block burns forever when on fire.

Type: *boolean*

### **lavaFlammable**
`read-only lavaFlammable: LavaFlammable;`

Whether the block can be ignited by adjacent lava.

Type: [*LavaFlammable*](LavaFlammable.md)

## Constants

### **componentId**
`static read-only componentId = "minecraft:flammable";`

Type: *string*
