---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/PlayerStartBreakingBlockAfterEventSignal.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# PlayerStartBreakingBlockAfterEventSignal Class

Manages callbacks that are connected to when a player starts breaking a block.

## Methods
- [subscribe](#subscribe)
- [unsubscribe](#unsubscribe)

### **subscribe**
`
subscribe(callback: (arg0: PlayerStartBreakingBlockAfterEvent) => void, options?: PlayerBreakingBlockEventOptions): (arg0: PlayerStartBreakingBlockAfterEvent) => void
`

Adds a callback that will be called when a player starts breaking a block.

#### **Parameters**
- **callback**: (arg0: [*PlayerStartBreakingBlockAfterEvent*](PlayerStartBreakingBlockAfterEvent.md)) => *void*
- **options**?: [*PlayerBreakingBlockEventOptions*](PlayerBreakingBlockEventOptions.md) = `null`

**Returns** (arg0: [*PlayerStartBreakingBlockAfterEvent*](PlayerStartBreakingBlockAfterEvent.md)) => *void*
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can be called in early-execution mode.

### **unsubscribe**
`
unsubscribe(callback: (arg0: PlayerStartBreakingBlockAfterEvent) => void): void
`

Removes a callback from being called when a player starts breaking a block.

#### **Parameters**
- **callback**: (arg0: [*PlayerStartBreakingBlockAfterEvent*](PlayerStartBreakingBlockAfterEvent.md)) => *void*
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can be called in early-execution mode.
