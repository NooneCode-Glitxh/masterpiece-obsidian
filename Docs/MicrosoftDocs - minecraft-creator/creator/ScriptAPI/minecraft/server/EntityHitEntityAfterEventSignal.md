---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/EntityHitEntityAfterEventSignal.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# EntityHitEntityAfterEventSignal Class

Manages callbacks that are connected to when an entity makes a melee attack on another entity.

## Methods
- [subscribe](#subscribe)
- [unsubscribe](#unsubscribe)

### **subscribe**
`
subscribe(callback: (arg0: EntityHitEntityAfterEvent) => void, options?: EntityEventOptions): (arg0: EntityHitEntityAfterEvent) => void
`

Adds a callback that will be called when an entity hits another entity.

#### **Parameters**
- **callback**: (arg0: [*EntityHitEntityAfterEvent*](EntityHitEntityAfterEvent.md)) => *void*
- **options**?: [*EntityEventOptions*](EntityEventOptions.md) = `null`

**Returns** (arg0: [*EntityHitEntityAfterEvent*](EntityHitEntityAfterEvent.md)) => *void*
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can be called in early-execution mode.

### **unsubscribe**
`
unsubscribe(callback: (arg0: EntityHitEntityAfterEvent) => void): void
`

Removes a callback from being called when an entity makes a melee attack on another entity.

#### **Parameters**
- **callback**: (arg0: [*EntityHitEntityAfterEvent*](EntityHitEntityAfterEvent.md)) => *void*
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can be called in early-execution mode.
