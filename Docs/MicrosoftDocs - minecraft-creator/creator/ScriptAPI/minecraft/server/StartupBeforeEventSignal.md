---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/StartupBeforeEventSignal.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# StartupBeforeEventSignal Class

## Methods
- [subscribe](#subscribe)
- [unsubscribe](#unsubscribe)

### **subscribe**
`
subscribe(callback: (arg0: StartupEvent) => void): (arg0: StartupEvent) => void
`

#### **Parameters**
- **callback**: (arg0: [*StartupEvent*](StartupEvent.md)) => *void*
  This closure is called with early-execution privilege.

**Returns** (arg0: [*StartupEvent*](StartupEvent.md)) => *void*
  The returned closure is called with early-execution privilege.
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can be called in early-execution mode.

### **unsubscribe**
`
unsubscribe(callback: (arg0: StartupEvent) => void): void
`

#### **Parameters**
- **callback**: (arg0: [*StartupEvent*](StartupEvent.md)) => *void*
  This closure is called with early-execution privilege.
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can be called in early-execution mode.
