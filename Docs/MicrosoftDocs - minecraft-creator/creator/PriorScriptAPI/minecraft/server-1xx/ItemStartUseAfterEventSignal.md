---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/PriorScriptAPI/minecraft/server-1xx/ItemStartUseAfterEventSignal.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# ItemStartUseAfterEventSignal Class (Version 1.x.x)

> [!IMPORTANT]
> This documentation is for an older version of this module. Go to the latest documentation [*here*](../../../scriptapi/minecraft/server/ItemStartUseAfterEventSignal.md).

Manages callbacks that are connected to the start of charging for a chargeable item.

## Methods
- [subscribe](#subscribe)
- [unsubscribe](#unsubscribe)

### **subscribe**
`
subscribe(callback: (arg0: ItemStartUseAfterEvent) => void): (arg0: ItemStartUseAfterEvent) => void
`

Adds a callback that will be called when a chargeable item starts charging.

#### **Parameters**
- **callback**: (arg0: [*ItemStartUseAfterEvent*](ItemStartUseAfterEvent.md)) => *void*

**Returns** (arg0: [*ItemStartUseAfterEvent*](ItemStartUseAfterEvent.md)) => *void*
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can be called in early-execution mode.

### **unsubscribe**
`
unsubscribe(callback: (arg0: ItemStartUseAfterEvent) => void): void
`

Removes a callback from being called when a chargeable item starts charging.

#### **Parameters**
- **callback**: (arg0: [*ItemStartUseAfterEvent*](ItemStartUseAfterEvent.md)) => *void*
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can be called in early-execution mode.
