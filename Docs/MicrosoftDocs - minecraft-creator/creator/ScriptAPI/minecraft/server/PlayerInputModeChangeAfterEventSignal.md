---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/PlayerInputModeChangeAfterEventSignal.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# PlayerInputModeChangeAfterEventSignal Class

Manages callbacks that are connected to player input mode.

## Methods
- [subscribe](#subscribe)
- [unsubscribe](#unsubscribe)

### **subscribe**
`
subscribe(callback: (arg0: PlayerInputModeChangeAfterEvent) => void): (arg0: PlayerInputModeChangeAfterEvent) => void
`

Adds a callback that will be called after the player input mode changes.

#### **Parameters**
- **callback**: (arg0: [*PlayerInputModeChangeAfterEvent*](PlayerInputModeChangeAfterEvent.md)) => *void*

**Returns** (arg0: [*PlayerInputModeChangeAfterEvent*](PlayerInputModeChangeAfterEvent.md)) => *void*
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can be called in early-execution mode.

### **unsubscribe**
`
unsubscribe(callback: (arg0: PlayerInputModeChangeAfterEvent) => void): void
`

Removes a callback from being called after the player input mode changes.

#### **Parameters**
- **callback**: (arg0: [*PlayerInputModeChangeAfterEvent*](PlayerInputModeChangeAfterEvent.md)) => *void*
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can be called in early-execution mode.
