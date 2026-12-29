---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/PressurePlatePopAfterEventSignal.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# PressurePlatePopAfterEventSignal Class

Manages callbacks that are connected to when a pressure plate is popped.

## Methods
- [subscribe](#subscribe)
- [unsubscribe](#unsubscribe)

### **subscribe**
`
subscribe(callback: (arg0: PressurePlatePopAfterEvent) => void): (arg0: PressurePlatePopAfterEvent) => void
`

Adds a callback that will be called when a pressure plate is popped.

#### **Parameters**
- **callback**: (arg0: [*PressurePlatePopAfterEvent*](PressurePlatePopAfterEvent.md)) => *void*

**Returns** (arg0: [*PressurePlatePopAfterEvent*](PressurePlatePopAfterEvent.md)) => *void*
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can be called in early-execution mode.

### **unsubscribe**
`
unsubscribe(callback: (arg0: PressurePlatePopAfterEvent) => void): void
`

Removes a callback from being called when a pressure plate is popped.

#### **Parameters**
- **callback**: (arg0: [*PressurePlatePopAfterEvent*](PressurePlatePopAfterEvent.md)) => *void*
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can be called in early-execution mode.
