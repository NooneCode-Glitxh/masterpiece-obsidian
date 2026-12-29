---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/SoundCompletedAfterEventSignal.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# SoundCompletedAfterEventSignal Class

Manages callbacks that are invoked when a tracked sound's declared duration elapses.

## Methods
- [subscribe](#subscribe)
- [unsubscribe](#unsubscribe)

### **subscribe**
`
subscribe(callback: (arg0: SoundCompletedAfterEvent) => void): (arg0: SoundCompletedAfterEvent) => void
`

Adds a callback that will be invoked when a tracked sound's declared duration elapses.

#### **Parameters**
- **callback**: (arg0: [*SoundCompletedAfterEvent*](SoundCompletedAfterEvent.md)) => *void*

**Returns** (arg0: [*SoundCompletedAfterEvent*](SoundCompletedAfterEvent.md)) => *void*
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can be called in early-execution mode.

### **unsubscribe**
`
unsubscribe(callback: (arg0: SoundCompletedAfterEvent) => void): void
`

Removes a callback from being invoked when a tracked sound's declared duration elapses.

#### **Parameters**
- **callback**: (arg0: [*SoundCompletedAfterEvent*](SoundCompletedAfterEvent.md)) => *void*
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can be called in early-execution mode.
