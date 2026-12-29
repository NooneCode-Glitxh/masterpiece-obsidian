---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/EntityStartSneakingAfterEventSignal.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# EntityStartSneakingAfterEventSignal Class

Manages callbacks that are connected to when an entity begins sneaking.

## Methods
- [subscribe](#subscribe)
- [unsubscribe](#unsubscribe)

### **subscribe**
`
subscribe(callback: (arg0: EntityStartSneakingAfterEvent) => void, options?: EntitySneakingChangedEventOptions): (arg0: EntityStartSneakingAfterEvent) => void
`

Adds a callback that will be called when an entity begins sneaking.

#### **Parameters**
- **callback**: (arg0: [*EntityStartSneakingAfterEvent*](EntityStartSneakingAfterEvent.md)) => *void*
- **options**?: [*EntitySneakingChangedEventOptions*](EntitySneakingChangedEventOptions.md) = `null`

**Returns** (arg0: [*EntityStartSneakingAfterEvent*](EntityStartSneakingAfterEvent.md)) => *void*
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can be called in early-execution mode.

### **unsubscribe**
`
unsubscribe(callback: (arg0: EntityStartSneakingAfterEvent) => void): void
`

Removes a callback from being called when an entity begins sneaking.

#### **Parameters**
- **callback**: (arg0: [*EntityStartSneakingAfterEvent*](EntityStartSneakingAfterEvent.md)) => *void*
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can be called in early-execution mode.
