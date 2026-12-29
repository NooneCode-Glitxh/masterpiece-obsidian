---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/EntityItemPickupBeforeEventSignal.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# EntityItemPickupBeforeEventSignal Class

Manages callbacks that are connected to when an entity will pick up an item.

## Methods
- [subscribe](#subscribe)
- [unsubscribe](#unsubscribe)

### **subscribe**
`
subscribe(callback: (arg0: EntityItemPickupBeforeEvent) => void, options?: EntityItemPickupEventOptions): (arg0: EntityItemPickupBeforeEvent) => void
`

Adds a callback that will be called when an entity will pick up an item.

#### **Parameters**
- **callback**: (arg0: [*EntityItemPickupBeforeEvent*](EntityItemPickupBeforeEvent.md)) => *void*
  This closure is called with restricted-execution privilege.
- **options**?: [*EntityItemPickupEventOptions*](EntityItemPickupEventOptions.md) = `null`

**Returns** (arg0: [*EntityItemPickupBeforeEvent*](EntityItemPickupBeforeEvent.md)) => *void*
  The returned closure is called with restricted-execution privilege.
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can be called in early-execution mode.

### **unsubscribe**
`
unsubscribe(callback: (arg0: EntityItemPickupBeforeEvent) => void): void
`

Removes a callback from being called when an entity will pick up an item.

#### **Parameters**
- **callback**: (arg0: [*EntityItemPickupBeforeEvent*](EntityItemPickupBeforeEvent.md)) => *void*
  This closure is called with restricted-execution privilege.
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can be called in early-execution mode.
