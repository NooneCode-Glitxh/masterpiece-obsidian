---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/PriorScriptAPI/minecraft/server-1xx/BlockFluidContainerComponent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# BlockFluidContainerComponent Class (Version 1.x.x)

> [!IMPORTANT]
> This documentation is for an older version of this module. Go to the latest documentation [*here*](../../../scriptapi/minecraft/server/BlockFluidContainerComponent.md).

## Extends
- [*BlockComponent*](BlockComponent.md)

Represents the fluid container of a block in the world. Used with blocks like cauldrons.

## Properties

### **fillLevel**
`fillLevel: number;`

Relative fill level of the fluid container.

Type: *number*

Notes:
  - This property can't be edited in restricted-execution mode.

### **fluidColor**
`fluidColor: RGBA;`

Custom color of the fluid in the container.

Type: [*RGBA*](RGBA.md)

Notes:
  - This property can't be edited in restricted-execution mode.

## Methods
- [addDye](#adddye)
- [getFluidType](#getfluidtype)
- [setFluidType](#setfluidtype)
- [setPotion](#setpotion)

### **addDye**
`
addDye(dye: ItemType): void
`

Adds a dye to the fluid. The dye color is combined with any existing custom color.

#### **Parameters**
- **dye**: [*ItemType*](ItemType.md)
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can throw errors.

### **getFluidType**
`
getFluidType(): FluidType
`

Gets the current fluid type in the container.

**Returns** [*FluidType*](FluidType.md)
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can throw errors.

### **setFluidType**
`
setFluidType(fluidType: FluidType): void
`

Sets the current fluid type in the container.

#### **Parameters**
- **fluidType**: [*FluidType*](FluidType.md)
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can throw errors.

### **setPotion**
`
setPotion(itemStack: ItemStack): void
`

Sets a potion item in the container. Changes the container's fluid type to potion.

#### **Parameters**
- **itemStack**: [*ItemStack*](ItemStack.md)
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can throw errors.

## Constants

### **componentId**
`static read-only componentId = "minecraft:fluidContainer";`

Type: *string*
