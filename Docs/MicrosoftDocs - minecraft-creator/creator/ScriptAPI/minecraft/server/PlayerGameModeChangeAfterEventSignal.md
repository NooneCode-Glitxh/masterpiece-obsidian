---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/PlayerGameModeChangeAfterEventSignal.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# PlayerGameModeChangeAfterEventSignal Class

Manages callbacks that are connected to after a players game mode is changed.

## Methods
- [subscribe](#subscribe)
- [unsubscribe](#unsubscribe)

### **subscribe**
`
subscribe(callback: (arg0: PlayerGameModeChangeAfterEvent) => void): (arg0: PlayerGameModeChangeAfterEvent) => void
`

Adds a callback that will be called after a players game mode is changed.

#### **Parameters**
- **callback**: (arg0: [*PlayerGameModeChangeAfterEvent*](PlayerGameModeChangeAfterEvent.md)) => *void*

**Returns** (arg0: [*PlayerGameModeChangeAfterEvent*](PlayerGameModeChangeAfterEvent.md)) => *void*
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can be called in early-execution mode.

### **unsubscribe**
`
unsubscribe(callback: (arg0: PlayerGameModeChangeAfterEvent) => void): void
`

Removes a callback from being called after a players game mode is changed.

#### **Parameters**
- **callback**: (arg0: [*PlayerGameModeChangeAfterEvent*](PlayerGameModeChangeAfterEvent.md)) => *void*
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can be called in early-execution mode.
