---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/ShutdownBeforeEventSignal.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# ShutdownBeforeEventSignal Class

Provides an adaptable interface for callers to subscribe to an event that fires before the game world shuts down. This event occurs after players have left, but before the world has closed.

## Methods
- [subscribe](#subscribe)
- [unsubscribe](#unsubscribe)

### **subscribe**
`
subscribe(callback: (arg0: ShutdownEvent) => void): (arg0: ShutdownEvent) => void
`

Adds a new subscriber callback to this event.

#### **Parameters**
- **callback**: (arg0: [*ShutdownEvent*](ShutdownEvent.md)) => *void*
  
  Function callback that is called when this event fires.
  This closure is called with restricted-execution privilege.

**Returns** (arg0: [*ShutdownEvent*](ShutdownEvent.md)) => *void*
  The returned closure is called with restricted-execution privilege.
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can be called in early-execution mode.

### **unsubscribe**
`
unsubscribe(callback: (arg0: ShutdownEvent) => void): void
`

Removes a subscriber callback previously subscribed to via the subscribe method.

#### **Parameters**
- **callback**: (arg0: [*ShutdownEvent*](ShutdownEvent.md)) => *void*
  
  Function closure that was previously passed to the subscribe method.
  This closure is called with restricted-execution privilege.
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can be called in early-execution mode.
