---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/PriorScriptAPI/minecraft/server-1xx/ItemUseAfterEventSignal.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# ItemUseAfterEventSignal Class (Version 1.x.x)

> [!IMPORTANT]
> This documentation is for an older version of this module. Go to the latest documentation [*here*](../../../scriptapi/minecraft/server/ItemUseAfterEventSignal.md).

Manages callbacks that are connected to an item use event.

## Methods
- [subscribe](#subscribe)
- [unsubscribe](#unsubscribe)

### **subscribe**
`
subscribe(callback: (arg0: ItemUseAfterEvent) => void): (arg0: ItemUseAfterEvent) => void
`

Adds a callback that will be called when an item is used.

#### **Parameters**
- **callback**: (arg0: [*ItemUseAfterEvent*](ItemUseAfterEvent.md)) => *void*

**Returns** (arg0: [*ItemUseAfterEvent*](ItemUseAfterEvent.md)) => *void*
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can be called in early-execution mode.

### **unsubscribe**
`
unsubscribe(callback: (arg0: ItemUseAfterEvent) => void): void
`

Removes a callback from being called when an item is used.

#### **Parameters**
- **callback**: (arg0: [*ItemUseAfterEvent*](ItemUseAfterEvent.md)) => *void*
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can be called in early-execution mode.
