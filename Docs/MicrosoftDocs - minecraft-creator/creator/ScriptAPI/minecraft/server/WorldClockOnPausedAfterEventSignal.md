---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/WorldClockOnPausedAfterEventSignal.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# WorldClockOnPausedAfterEventSignal Class

Manages callbacks that are connected to a [*@minecraft/server.WorldClock*](../../../scriptapi/minecraft/server/WorldClock.md) being paused.

## Methods
- [subscribe](#subscribe)
- [unsubscribe](#unsubscribe)

### **subscribe**
`
subscribe(callback: (arg0: WorldClockOnPausedAfterEvent) => void, options?: WorldClockEventOptions): (arg0: WorldClockOnPausedAfterEvent) => void
`

Adds a callback that will be called when a world clock is paused.

#### **Parameters**
- **callback**: (arg0: [*WorldClockOnPausedAfterEvent*](WorldClockOnPausedAfterEvent.md)) => *void*
- **options**?: [*WorldClockEventOptions*](WorldClockEventOptions.md) = `null`

**Returns** (arg0: [*WorldClockOnPausedAfterEvent*](WorldClockOnPausedAfterEvent.md)) => *void*
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can be called in early-execution mode.

### **unsubscribe**
`
unsubscribe(callback: (arg0: WorldClockOnPausedAfterEvent) => void): void
`

Removes a callback from being called when a world clock is paused.

#### **Parameters**
- **callback**: (arg0: [*WorldClockOnPausedAfterEvent*](WorldClockOnPausedAfterEvent.md)) => *void*
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can be called in early-execution mode.
