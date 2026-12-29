---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/WorldClockOnTimeMarkerAfterEventSignal.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# WorldClockOnTimeMarkerAfterEventSignal Class

Manages callbacks that are connected to when the time of a [*@minecraft/server.WorldClock*](../../../scriptapi/minecraft/server/WorldClock.md) hits a [*@minecraft/server.TimeMarker*](../../../scriptapi/minecraft/server/TimeMarker.md).

## Methods
- [subscribe](#subscribe)
- [unsubscribe](#unsubscribe)

### **subscribe**
`
subscribe(callback: (arg0: WorldClockOnTimeMarkerAfterEvent) => void, options?: WorldClockTimeMarkerEventOptions): (arg0: WorldClockOnTimeMarkerAfterEvent) => void
`

Adds a callback that will be called when a world clock's time hits a time marker.

#### **Parameters**
- **callback**: (arg0: [*WorldClockOnTimeMarkerAfterEvent*](WorldClockOnTimeMarkerAfterEvent.md)) => *void*
- **options**?: [*WorldClockTimeMarkerEventOptions*](WorldClockTimeMarkerEventOptions.md) = `null`

**Returns** (arg0: [*WorldClockOnTimeMarkerAfterEvent*](WorldClockOnTimeMarkerAfterEvent.md)) => *void*
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can be called in early-execution mode.

### **unsubscribe**
`
unsubscribe(callback: (arg0: WorldClockOnTimeMarkerAfterEvent) => void): void
`

Removes a callback from being called when a world clock's time hits a time marker.

#### **Parameters**
- **callback**: (arg0: [*WorldClockOnTimeMarkerAfterEvent*](WorldClockOnTimeMarkerAfterEvent.md)) => *void*
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can be called in early-execution mode.
