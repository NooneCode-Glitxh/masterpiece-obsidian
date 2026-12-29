---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/VirtualContainerCloseAfterEventSignal.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# VirtualContainerCloseAfterEventSignal Class

> [!CAUTION]
> This class is still in pre-release.  Its signature may change or it may be removed in future releases.

Manages callbacks that are invoked when a player's virtual container screen closes.

## Methods
- [subscribe](#subscribe)
- [unsubscribe](#unsubscribe)

### **subscribe**
`
subscribe(callback: (arg0: VirtualContainerCloseAfterEvent) => void, options?: VirtualContainerEventOptions): (arg0: VirtualContainerCloseAfterEvent) => void
`

Adds a callback that will be called when a player's virtual container screen closes.

#### **Parameters**
- **callback**: (arg0: [*VirtualContainerCloseAfterEvent*](VirtualContainerCloseAfterEvent.md)) => *void*
  
  Function callback that is called when this event fires.
- **options**?: [*VirtualContainerEventOptions*](VirtualContainerEventOptions.md) = `null`
  
  Additional filtering options for the event subscription.

**Returns** (arg0: [*VirtualContainerCloseAfterEvent*](VirtualContainerCloseAfterEvent.md)) => *void*
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can be called in early-execution mode.

### **unsubscribe**
`
unsubscribe(callback: (arg0: VirtualContainerCloseAfterEvent) => void): void
`

Removes a callback from being called when a player's virtual container screen closes.

#### **Parameters**
- **callback**: (arg0: [*VirtualContainerCloseAfterEvent*](VirtualContainerCloseAfterEvent.md)) => *void*
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can be called in early-execution mode.
