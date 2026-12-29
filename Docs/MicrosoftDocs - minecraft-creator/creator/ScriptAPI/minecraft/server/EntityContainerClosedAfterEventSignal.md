---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/EntityContainerClosedAfterEventSignal.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# EntityContainerClosedAfterEventSignal Class

Manages callbacks that are connected to when an entity container is closed.

## Methods
- [subscribe](#subscribe)
- [unsubscribe](#unsubscribe)

### **subscribe**
`
subscribe(callback: (arg0: EntityContainerClosedAfterEvent) => void, options?: EntityContainerAccessEventOptions): (arg0: EntityContainerClosedAfterEvent) => void
`

Adds a callback that will be called when an entity container is closed.

#### **Parameters**
- **callback**: (arg0: [*EntityContainerClosedAfterEvent*](EntityContainerClosedAfterEvent.md)) => *void*
- **options**?: [*EntityContainerAccessEventOptions*](EntityContainerAccessEventOptions.md) = `null`

**Returns** (arg0: [*EntityContainerClosedAfterEvent*](EntityContainerClosedAfterEvent.md)) => *void*
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can be called in early-execution mode.

### **unsubscribe**
`
unsubscribe(callback: (arg0: EntityContainerClosedAfterEvent) => void): void
`

Removes a callback from being called when an entity container is closed.

#### **Parameters**
- **callback**: (arg0: [*EntityContainerClosedAfterEvent*](EntityContainerClosedAfterEvent.md)) => *void*
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can be called in early-execution mode.
