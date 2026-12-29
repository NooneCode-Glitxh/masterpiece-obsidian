---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/PriorScriptAPI/minecraft/server-1xx/ItemStopUseAfterEventSignal.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# ItemStopUseAfterEventSignal Class (Version 1.x.x)

> [!IMPORTANT]
> This documentation is for an older version of this module. Go to the latest documentation [*here*](../../../scriptapi/minecraft/server/ItemStopUseAfterEventSignal.md).

Manages callbacks that are connected to the stopping of charging for an item that has a registered minecraft:chargeable component.

## Methods
- [subscribe](#subscribe)
- [unsubscribe](#unsubscribe)

### **subscribe**
`
subscribe(callback: (arg0: ItemStopUseAfterEvent) => void): (arg0: ItemStopUseAfterEvent) => void
`

Adds a callback that will be called when a chargeable item stops charging.

#### **Parameters**
- **callback**: (arg0: [*ItemStopUseAfterEvent*](ItemStopUseAfterEvent.md)) => *void*

**Returns** (arg0: [*ItemStopUseAfterEvent*](ItemStopUseAfterEvent.md)) => *void*
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can be called in early-execution mode.

### **unsubscribe**
`
unsubscribe(callback: (arg0: ItemStopUseAfterEvent) => void): void
`

Removes a callback from being called when a chargeable item stops charging.

#### **Parameters**
- **callback**: (arg0: [*ItemStopUseAfterEvent*](ItemStopUseAfterEvent.md)) => *void*
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can be called in early-execution mode.
