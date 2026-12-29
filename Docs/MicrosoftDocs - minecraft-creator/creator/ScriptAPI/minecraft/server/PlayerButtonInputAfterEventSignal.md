---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/PlayerButtonInputAfterEventSignal.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# PlayerButtonInputAfterEventSignal Class

Manages callbacks that are connected to player inputs.

## Methods
- [subscribe](#subscribe)
- [unsubscribe](#unsubscribe)

### **subscribe**
`
subscribe(callback: (arg0: PlayerButtonInputAfterEvent) => void, options?: InputEventOptions): (arg0: PlayerButtonInputAfterEvent) => void
`

Adds a callback that will be called after the player performs an input.

#### **Parameters**
- **callback**: (arg0: [*PlayerButtonInputAfterEvent*](PlayerButtonInputAfterEvent.md)) => *void*
- **options**?: [*InputEventOptions*](InputEventOptions.md) = `null`

**Returns** (arg0: [*PlayerButtonInputAfterEvent*](PlayerButtonInputAfterEvent.md)) => *void*
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can be called in early-execution mode.

### **unsubscribe**
`
unsubscribe(callback: (arg0: PlayerButtonInputAfterEvent) => void): void
`

Removes a callback from being called after the player performs an input.

#### **Parameters**
- **callback**: (arg0: [*PlayerButtonInputAfterEvent*](PlayerButtonInputAfterEvent.md)) => *void*
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can be called in early-execution mode.
