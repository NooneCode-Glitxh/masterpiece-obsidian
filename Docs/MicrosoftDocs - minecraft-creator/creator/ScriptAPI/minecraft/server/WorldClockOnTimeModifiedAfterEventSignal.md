---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/WorldClockOnTimeModifiedAfterEventSignal.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# WorldClockOnTimeModifiedAfterEventSignal Class

Manages callbacks that are connected to changes to the time of a [*@minecraft/server.WorldClock*](../../../scriptapi/minecraft/server/WorldClock.md).

## Methods
- [subscribe](#subscribe)
- [unsubscribe](#unsubscribe)

### **subscribe**
`
subscribe(callback: (arg0: WorldClockOnTimeModifiedAfterEvent) => void, options?: WorldClockEventOptions): (arg0: WorldClockOnTimeModifiedAfterEvent) => void
`

Adds a callback that will be called when a world clock's time is modified.

#### **Parameters**
- **callback**: (arg0: [*WorldClockOnTimeModifiedAfterEvent*](WorldClockOnTimeModifiedAfterEvent.md)) => *void*
- **options**?: [*WorldClockEventOptions*](WorldClockEventOptions.md) = `null`

**Returns** (arg0: [*WorldClockOnTimeModifiedAfterEvent*](WorldClockOnTimeModifiedAfterEvent.md)) => *void*
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can be called in early-execution mode.

### **unsubscribe**
`
unsubscribe(callback: (arg0: WorldClockOnTimeModifiedAfterEvent) => void): void
`

Removes a callback from being called when a world clock's time is modified.

#### **Parameters**
- **callback**: (arg0: [*WorldClockOnTimeModifiedAfterEvent*](WorldClockOnTimeModifiedAfterEvent.md)) => *void*
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can be called in early-execution mode.
