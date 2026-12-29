---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/PlayerCraftRecipeEventOptions.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# PlayerCraftRecipeEventOptions Interface

Contains options for filtering player craft recipe events.

## Properties

### **blockFilter**
`blockFilter?: BlockFilter;`

Filter for the block where the recipe is crafted.

Type: [*BlockFilter*](BlockFilter.md)

### **itemFilter**
`itemFilter?: ItemFilter;`

Filter for the item crafted by the player.

Type: [*ItemFilter*](ItemFilter.md)

### **playerFilter**
`playerFilter?: EntityFilter;`

Filter for the player crafting the recipe.

Type: [*EntityFilter*](EntityFilter.md)
