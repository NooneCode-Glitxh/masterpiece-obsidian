---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/WorldClockOnRestartBeforeEventSignal.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# WorldClockOnRestartBeforeEventSignal Class

Manages callbacks that are connected to a [*@minecraft/server.WorldClock*](../../../scriptapi/minecraft/server/WorldClock.md) restarting.

## Methods
- [subscribe](#subscribe)
- [unsubscribe](#unsubscribe)

### **subscribe**
`
subscribe(callback: (arg0: WorldClockOnRestartBeforeEvent) => void, options?: WorldClockEventOptions): (arg0: WorldClockOnRestartBeforeEvent) => void
`

Adds a callback that will be called when a world clock is restarting.

#### **Parameters**
- **callback**: (arg0: [*WorldClockOnRestartBeforeEvent*](WorldClockOnRestartBeforeEvent.md)) => *void*
  This closure is called with restricted-execution privilege.
- **options**?: [*WorldClockEventOptions*](WorldClockEventOptions.md) = `null`

**Returns** (arg0: [*WorldClockOnRestartBeforeEvent*](WorldClockOnRestartBeforeEvent.md)) => *void*
  The returned closure is called with restricted-execution privilege.
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can be called in early-execution mode.

### **unsubscribe**
`
unsubscribe(callback: (arg0: WorldClockOnRestartBeforeEvent) => void): void
`

Removes a callback from being called when a world clock is restarting.

#### **Parameters**
- **callback**: (arg0: [*WorldClockOnRestartBeforeEvent*](WorldClockOnRestartBeforeEvent.md)) => *void*
  This closure is called with restricted-execution privilege.
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can be called in early-execution mode.
