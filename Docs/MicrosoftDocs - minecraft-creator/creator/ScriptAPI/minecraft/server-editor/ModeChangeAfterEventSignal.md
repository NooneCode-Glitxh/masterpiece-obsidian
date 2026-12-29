---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/ModeChangeAfterEventSignal.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# ModeChangeAfterEventSignal Class

Manages callbacks that are connected to when a player editor mode changes.

## Methods
- [subscribe](#subscribe)
- [unsubscribe](#unsubscribe)

### **subscribe**
`
subscribe(callback: (arg0: ModeChangeAfterEvent) => void): (arg0: ModeChangeAfterEvent) => void
`

Subscribes the specified callback to an editor mode change after event.

#### **Parameters**
- **callback**: (arg0: [*ModeChangeAfterEvent*](ModeChangeAfterEvent.md)) => *void*

**Returns** (arg0: [*ModeChangeAfterEvent*](ModeChangeAfterEvent.md)) => *void*
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can be called in early-execution mode.

### **unsubscribe**
`
unsubscribe(callback: (arg0: ModeChangeAfterEvent) => void): void
`

Removes the specified callback from an editor mode change after event.

#### **Parameters**
- **callback**: (arg0: [*ModeChangeAfterEvent*](ModeChangeAfterEvent.md)) => *void*
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can be called in early-execution mode.
