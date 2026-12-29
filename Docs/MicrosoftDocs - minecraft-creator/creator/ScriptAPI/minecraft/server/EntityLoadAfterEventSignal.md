---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/EntityLoadAfterEventSignal.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# EntityLoadAfterEventSignal Class

Registers a script-based event handler for handling what happens when an entity loads.

## Methods
- [subscribe](#subscribe)
- [unsubscribe](#unsubscribe)

### **subscribe**
`
subscribe(callback: (arg0: EntityLoadAfterEvent) => void): (arg0: EntityLoadAfterEvent) => void
`

Method to register an event handler for what happens when an entity loads.

#### **Parameters**
- **callback**: (arg0: [*EntityLoadAfterEvent*](EntityLoadAfterEvent.md)) => *void*
  
  Function that handles the load event.

**Returns** (arg0: [*EntityLoadAfterEvent*](EntityLoadAfterEvent.md)) => *void*
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can be called in early-execution mode.

### **unsubscribe**
`
unsubscribe(callback: (arg0: EntityLoadAfterEvent) => void): void
`

Unregisters a method that was previously subscribed to the subscription event.

#### **Parameters**
- **callback**: (arg0: [*EntityLoadAfterEvent*](EntityLoadAfterEvent.md)) => *void*
  
  Original function that was passed into the subscribe event, that is to be unregistered.
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can be called in early-execution mode.
