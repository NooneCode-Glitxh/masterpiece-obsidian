---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/WorldClockOnResumedAfterEventSignal.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# WorldClockOnResumedAfterEventSignal Class

Manages callbacks that are connected to a [*@minecraft/server.WorldClock*](../../../scriptapi/minecraft/server/WorldClock.md) being resumed.

## Methods
- [subscribe](#subscribe)
- [unsubscribe](#unsubscribe)

### **subscribe**
`
subscribe(callback: (arg0: WorldClockOnResumedAfterEvent) => void, options?: WorldClockEventOptions): (arg0: WorldClockOnResumedAfterEvent) => void
`

Adds a callback that will be called when a world clock is resumed.

#### **Parameters**
- **callback**: (arg0: [*WorldClockOnResumedAfterEvent*](WorldClockOnResumedAfterEvent.md)) => *void*
- **options**?: [*WorldClockEventOptions*](WorldClockEventOptions.md) = `null`

**Returns** (arg0: [*WorldClockOnResumedAfterEvent*](WorldClockOnResumedAfterEvent.md)) => *void*
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can be called in early-execution mode.

### **unsubscribe**
`
unsubscribe(callback: (arg0: WorldClockOnResumedAfterEvent) => void): void
`

Removes a callback from being called when a world clock is resumed.

#### **Parameters**
- **callback**: (arg0: [*WorldClockOnResumedAfterEvent*](WorldClockOnResumedAfterEvent.md)) => *void*
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can be called in early-execution mode.
