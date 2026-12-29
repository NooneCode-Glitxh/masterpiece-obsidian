---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/ItemReleaseUseAfterEventSignal.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# ItemReleaseUseAfterEventSignal Class

Manages callbacks that are connected to the releasing of charging for a chargeable item.

## Methods
- [subscribe](#subscribe)
- [unsubscribe](#unsubscribe)

### **subscribe**
`
subscribe(callback: (arg0: ItemReleaseUseAfterEvent) => void): (arg0: ItemReleaseUseAfterEvent) => void
`

Adds a callback that will be called when a chargeable item is released from charging.

#### **Parameters**
- **callback**: (arg0: [*ItemReleaseUseAfterEvent*](ItemReleaseUseAfterEvent.md)) => *void*

**Returns** (arg0: [*ItemReleaseUseAfterEvent*](ItemReleaseUseAfterEvent.md)) => *void*
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can be called in early-execution mode.

### **unsubscribe**
`
unsubscribe(callback: (arg0: ItemReleaseUseAfterEvent) => void): void
`

Removes a callback from being called when a chargeable item is released from charging.

#### **Parameters**
- **callback**: (arg0: [*ItemReleaseUseAfterEvent*](ItemReleaseUseAfterEvent.md)) => *void*
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can be called in early-execution mode.
