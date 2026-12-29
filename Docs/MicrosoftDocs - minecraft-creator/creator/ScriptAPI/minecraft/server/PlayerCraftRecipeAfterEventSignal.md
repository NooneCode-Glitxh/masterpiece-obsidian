---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/PlayerCraftRecipeAfterEventSignal.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# PlayerCraftRecipeAfterEventSignal Class

Manages callbacks that are connected to when a player crafts a recipe.

## Methods
- [subscribe](#subscribe)
- [unsubscribe](#unsubscribe)

### **subscribe**
`
subscribe(callback: (arg0: PlayerCraftRecipeAfterEvent) => void, options?: PlayerCraftRecipeEventOptions): (arg0: PlayerCraftRecipeAfterEvent) => void
`

Adds a callback that will be called when a player crafts a recipe.

#### **Parameters**
- **callback**: (arg0: [*PlayerCraftRecipeAfterEvent*](PlayerCraftRecipeAfterEvent.md)) => *void*
  
  Function callback that is called when this event fires.
- **options**?: [*PlayerCraftRecipeEventOptions*](PlayerCraftRecipeEventOptions.md) = `null`
  
  Additional filtering options for the event subscription.

**Returns** (arg0: [*PlayerCraftRecipeAfterEvent*](PlayerCraftRecipeAfterEvent.md)) => *void*
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can be called in early-execution mode.

### **unsubscribe**
`
unsubscribe(callback: (arg0: PlayerCraftRecipeAfterEvent) => void): void
`

Removes a callback from being called when a player crafts a recipe.

#### **Parameters**
- **callback**: (arg0: [*PlayerCraftRecipeAfterEvent*](PlayerCraftRecipeAfterEvent.md)) => *void*
  
  The callback to remove from the event subscription.
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can be called in early-execution mode.
