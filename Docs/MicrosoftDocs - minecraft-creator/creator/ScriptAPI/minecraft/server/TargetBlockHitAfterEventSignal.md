---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/TargetBlockHitAfterEventSignal.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# TargetBlockHitAfterEventSignal Class

Manages callbacks that are connected to when a target block is hit.

## Methods
- [subscribe](#subscribe)
- [unsubscribe](#unsubscribe)

### **subscribe**
`
subscribe(callback: (arg0: TargetBlockHitAfterEvent) => void): (arg0: TargetBlockHitAfterEvent) => void
`

Adds a callback that will be called when a target block is hit.

#### **Parameters**
- **callback**: (arg0: [*TargetBlockHitAfterEvent*](TargetBlockHitAfterEvent.md)) => *void*

**Returns** (arg0: [*TargetBlockHitAfterEvent*](TargetBlockHitAfterEvent.md)) => *void*
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can be called in early-execution mode.

### **unsubscribe**
`
unsubscribe(callback: (arg0: TargetBlockHitAfterEvent) => void): void
`

Removes a callback from being called when a target block is hit.

#### **Parameters**
- **callback**: (arg0: [*TargetBlockHitAfterEvent*](TargetBlockHitAfterEvent.md)) => *void*
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can be called in early-execution mode.
