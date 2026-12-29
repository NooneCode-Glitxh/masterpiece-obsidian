---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/PlayerCraftRecipeAfterEvent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# PlayerCraftRecipeAfterEvent Class

Contains information regarding a player crafting a recipe.

## Properties

### **block**
`read-only block?: Block;`

The block where the recipe was crafted, if applicable.

Type: [*Block*](Block.md)

### **itemStack**
`read-only itemStack?: ItemStack;`

The item stack crafted by the player.

Type: [*ItemStack*](ItemStack.md)

### **player**
`read-only player: Player;`

The player who crafted the recipe.

Type: [*Player*](Player.md)
