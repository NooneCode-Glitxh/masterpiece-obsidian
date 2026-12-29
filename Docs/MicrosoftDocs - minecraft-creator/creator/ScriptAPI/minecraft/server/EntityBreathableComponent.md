---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/EntityBreathableComponent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# EntityBreathableComponent Class

## Extends
- [*EntityComponent*](EntityComponent.md)

Defines what blocks this entity can breathe in and gives them the ability to suffocate.

## Properties

::: moniker range="=minecraft-bedrock-experimental"
### **airSupply**
`airSupply: number;`

The current air supply of the entity.

Type: *number*

> [!CAUTION]
> This property is still in pre-release.  Its signature may change or it may be removed in future releases.

Notes:
  - This property can't be edited in restricted-execution mode.
  - This property can throw errors when used.
    - Will throw an error if the air supply is out of bounds [suffocationTime, maxAirSupply].
::: moniker-end

### **breathesAir**
`read-only breathesAir: boolean;`

If true, this entity can breathe in air.

Type: *boolean*

Notes:
  - This property can throw errors when used.

### **breathesLava**
`read-only breathesLava: boolean;`

If true, this entity can breathe in lava.

Type: *boolean*

Notes:
  - This property can throw errors when used.

### **breathesSolids**
`read-only breathesSolids: boolean;`

If true, this entity can breathe in solid blocks.

Type: *boolean*

Notes:
  - This property can throw errors when used.

### **breathesWater**
`read-only breathesWater: boolean;`

If true, this entity can breathe in water.

Type: *boolean*

Notes:
  - This property can throw errors when used.

::: moniker range="=minecraft-bedrock-experimental"
### **canBreathe**
`read-only canBreathe: boolean;`

If true, the entity is able to breathe.

Type: *boolean*

> [!CAUTION]
> This property is still in pre-release.  Its signature may change or it may be removed in future releases.

Notes:
  - This property can throw errors when used.
::: moniker-end

### **generatesBubbles**
`read-only generatesBubbles: boolean;`

If true, this entity will have visible bubbles while in water.

Type: *boolean*

Notes:
  - This property can throw errors when used.

### **inhaleTime**
`read-only inhaleTime: number;`

Time in seconds to recover breath to maximum.

Type: *number*

Notes:
  - This property can throw errors when used.

### **suffocateTime**
`read-only suffocateTime: number;`

Time in seconds between suffocation damage.

Type: *number*

Notes:
  - This property can throw errors when used.

### **totalSupply**
`read-only totalSupply: number;`

Time in seconds the entity can hold its breath.

Type: *number*

Notes:
  - This property can throw errors when used.

## Methods
- [getBreatheBlocks](#getbreatheblocks)
- [getNonBreatheBlocks](#getnonbreatheblocks)

### **getBreatheBlocks**
`
getBreatheBlocks(): BlockPermutation[]
`

List of blocks this entity can breathe in, in addition to the separate properties for classes of blocks.

**Returns** [*BlockPermutation*](BlockPermutation.md)[]
  
Notes:
- This function can throw errors.

### **getNonBreatheBlocks**
`
getNonBreatheBlocks(): BlockPermutation[]
`

List of blocks this entity can't breathe in.

**Returns** [*BlockPermutation*](BlockPermutation.md)[]
  
Notes:
- This function can throw errors.

## Constants

### **componentId**
`static read-only componentId = "minecraft:breathable";`

Type: *string*
