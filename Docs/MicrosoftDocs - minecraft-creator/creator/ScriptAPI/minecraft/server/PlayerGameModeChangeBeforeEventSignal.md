---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/PlayerGameModeChangeBeforeEventSignal.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# PlayerGameModeChangeBeforeEventSignal Class

Manages callbacks that are connected to before a players game mode is changed.

## Methods
- [subscribe](#subscribe)
- [unsubscribe](#unsubscribe)

### **subscribe**
`
subscribe(callback: (arg0: PlayerGameModeChangeBeforeEvent) => void): (arg0: PlayerGameModeChangeBeforeEvent) => void
`

Adds a callback that will be called before a players game mode is changed.

#### **Parameters**
- **callback**: (arg0: [*PlayerGameModeChangeBeforeEvent*](PlayerGameModeChangeBeforeEvent.md)) => *void*
  This closure is called with restricted-execution privilege.

**Returns** (arg0: [*PlayerGameModeChangeBeforeEvent*](PlayerGameModeChangeBeforeEvent.md)) => *void*
  The returned closure is called with restricted-execution privilege.
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can be called in early-execution mode.

### **unsubscribe**
`
unsubscribe(callback: (arg0: PlayerGameModeChangeBeforeEvent) => void): void
`

Removes a callback from being called before a players game mode is changed.

#### **Parameters**
- **callback**: (arg0: [*PlayerGameModeChangeBeforeEvent*](PlayerGameModeChangeBeforeEvent.md)) => *void*
  This closure is called with restricted-execution privilege.
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can be called in early-execution mode.
