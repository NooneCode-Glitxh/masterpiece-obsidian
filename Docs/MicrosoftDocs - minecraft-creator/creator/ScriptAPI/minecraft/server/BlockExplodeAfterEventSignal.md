---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/BlockExplodeAfterEventSignal.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# BlockExplodeAfterEventSignal Class

Manages callbacks that are connected to when an explosion occurs, as it impacts individual blocks.

## Methods
- [subscribe](#subscribe)
- [unsubscribe](#unsubscribe)

### **subscribe**
`
subscribe(callback: (arg0: BlockExplodeAfterEvent) => void): (arg0: BlockExplodeAfterEvent) => void
`

Adds a callback that will be called when an explosion occurs, as it impacts individual blocks.

#### **Parameters**
- **callback**: (arg0: [*BlockExplodeAfterEvent*](BlockExplodeAfterEvent.md)) => *void*

**Returns** (arg0: [*BlockExplodeAfterEvent*](BlockExplodeAfterEvent.md)) => *void*
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can be called in early-execution mode.

### **unsubscribe**
`
unsubscribe(callback: (arg0: BlockExplodeAfterEvent) => void): void
`

Removes a callback from being called when an explosion occurs, as it impacts individual blocks.

#### **Parameters**
- **callback**: (arg0: [*BlockExplodeAfterEvent*](BlockExplodeAfterEvent.md)) => *void*
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can be called in early-execution mode.
