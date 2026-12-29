---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/WorldLoadAfterEventSignal.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# WorldLoadAfterEventSignal Class

## Methods
- [subscribe](#subscribe)
- [unsubscribe](#unsubscribe)

### **subscribe**
`
subscribe(callback: (arg0: WorldLoadAfterEvent) => void): (arg0: WorldLoadAfterEvent) => void
`

#### **Parameters**
- **callback**: (arg0: [*WorldLoadAfterEvent*](WorldLoadAfterEvent.md)) => *void*

**Returns** (arg0: [*WorldLoadAfterEvent*](WorldLoadAfterEvent.md)) => *void*
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can be called in early-execution mode.

### **unsubscribe**
`
unsubscribe(callback: (arg0: WorldLoadAfterEvent) => void): void
`

#### **Parameters**
- **callback**: (arg0: [*WorldLoadAfterEvent*](WorldLoadAfterEvent.md)) => *void*
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can be called in early-execution mode.
