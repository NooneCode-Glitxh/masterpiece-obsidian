---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/BlockRecipeCraftingComponent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# BlockRecipeCraftingComponent Class

## Extends
- [*BlockComponent*](BlockComponent.md)

Represents a block component that provides access to recipe crafting.

## Properties

### **players**
`read-only players: Player[];`

Returns an array of all players currently interacting with this block.

Type: [*Player*](Player.md)[]

## Methods
- [getCraftingContext](#getcraftingcontext)

### **getCraftingContext**
`
getCraftingContext(player: Player): RecipeCraftingContext | undefined
`

Gets the recipe crafting context for a player interacting with this block.

#### **Parameters**
- **player**: [*Player*](Player.md)
  
  The player for whom to retrieve the crafting context.

**Returns** [*RecipeCraftingContext*](RecipeCraftingContext.md) | *undefined* - The current recipe crafting context for the player, or undefined if the player isn't crafting.
  
Notes:
- This function can throw errors.
  - Throws [*@minecraft/common.EngineError*](../../../scriptapi/minecraft/common/EngineError.md), [*InvalidEntityError*](InvalidEntityError.md)

## Constants

### **componentId**
`static read-only componentId = "minecraft:recipe_crafting";`

Type: *string*
