---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/EntityItemDropAfterEventSignal.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# EntityItemDropAfterEventSignal Class

Manages callbacks that are connected to when an entity has dropped items.

## Methods
- [subscribe](#subscribe)
- [unsubscribe](#unsubscribe)

### **subscribe**
`
subscribe(callback: (arg0: EntityItemDropAfterEvent) => void, options?: EntityItemDropEventOptions): (arg0: EntityItemDropAfterEvent) => void
`

Adds a callback that will be called when an entity has dropped items.

#### **Parameters**
- **callback**: (arg0: [*EntityItemDropAfterEvent*](EntityItemDropAfterEvent.md)) => *void*
- **options**?: [*EntityItemDropEventOptions*](EntityItemDropEventOptions.md) = `null`

**Returns** (arg0: [*EntityItemDropAfterEvent*](EntityItemDropAfterEvent.md)) => *void*
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can be called in early-execution mode.

### **unsubscribe**
`
unsubscribe(callback: (arg0: EntityItemDropAfterEvent) => void): void
`

Removes a callback from being called when an entity has dropped items.

#### **Parameters**
- **callback**: (arg0: [*EntityItemDropAfterEvent*](EntityItemDropAfterEvent.md)) => *void*
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can be called in early-execution mode.
