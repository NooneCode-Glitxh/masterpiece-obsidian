---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/ItemCompleteUseAfterEventSignal.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# ItemCompleteUseAfterEventSignal Class

Manages callbacks that are connected to the completion of charging for a chargeable item.

## Methods
- [subscribe](#subscribe)
- [unsubscribe](#unsubscribe)

### **subscribe**
`
subscribe(callback: (arg0: ItemCompleteUseAfterEvent) => void): (arg0: ItemCompleteUseAfterEvent) => void
`

Adds a callback that will be called when a chargeable item completes charging.

#### **Parameters**
- **callback**: (arg0: [*ItemCompleteUseAfterEvent*](ItemCompleteUseAfterEvent.md)) => *void*

**Returns** (arg0: [*ItemCompleteUseAfterEvent*](ItemCompleteUseAfterEvent.md)) => *void*
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can be called in early-execution mode.

### **unsubscribe**
`
unsubscribe(callback: (arg0: ItemCompleteUseAfterEvent) => void): void
`

Removes a callback from being called when a chargeable item completes charging.

#### **Parameters**
- **callback**: (arg0: [*ItemCompleteUseAfterEvent*](ItemCompleteUseAfterEvent.md)) => *void*
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can be called in early-execution mode.
