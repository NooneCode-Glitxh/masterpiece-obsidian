---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/PriorScriptAPI/minecraft/server-1xx/EntityDieAfterEventSignal.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# EntityDieAfterEventSignal Class (Version 1.x.x)

> [!IMPORTANT]
> This documentation is for an older version of this module. Go to the latest documentation [*here*](../../../scriptapi/minecraft/server/EntityDieAfterEventSignal.md).

Supports registering for an event that fires after an entity has died.

## Methods
- [subscribe](#subscribe)
- [unsubscribe](#unsubscribe)

### **subscribe**
`
subscribe(callback: (arg0: EntityDieAfterEvent) => void, options?: EntityEventOptions): (arg0: EntityDieAfterEvent) => void
`

Subscribes to an event that fires when an entity dies.

#### **Parameters**
- **callback**: (arg0: [*EntityDieAfterEvent*](EntityDieAfterEvent.md)) => *void*
  
  Function to call when an entity dies.
- **options**?: [*EntityEventOptions*](EntityEventOptions.md) = `null`
  
  Additional filtering options for when the subscription fires.

**Returns** (arg0: [*EntityDieAfterEvent*](EntityDieAfterEvent.md)) => *void* - Returns the closure that can be used in future downstream calls to unsubscribe.
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can be called in early-execution mode.

### **unsubscribe**
`
unsubscribe(callback: (arg0: EntityDieAfterEvent) => void): void
`

Stops this event from calling your function when an entity dies.

#### **Parameters**
- **callback**: (arg0: [*EntityDieAfterEvent*](EntityDieAfterEvent.md)) => *void*
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can be called in early-execution mode.
