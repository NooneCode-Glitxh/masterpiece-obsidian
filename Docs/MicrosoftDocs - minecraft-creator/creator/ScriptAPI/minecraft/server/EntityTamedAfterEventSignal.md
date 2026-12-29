---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/EntityTamedAfterEventSignal.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# EntityTamedAfterEventSignal Class

Manages callbacks that are connected to when an entity is tamed.

## Methods
- [subscribe](#subscribe)
- [unsubscribe](#unsubscribe)

### **subscribe**
`
subscribe(callback: (arg0: EntityTamedAfterEvent) => void, options?: EntityTamedEventOptions): (arg0: EntityTamedAfterEvent) => void
`

#### **Parameters**
- **callback**: (arg0: [*EntityTamedAfterEvent*](EntityTamedAfterEvent.md)) => *void*
- **options**?: [*EntityTamedEventOptions*](EntityTamedEventOptions.md) = `null`

**Returns** (arg0: [*EntityTamedAfterEvent*](EntityTamedAfterEvent.md)) => *void*
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can be called in early-execution mode.

### **unsubscribe**
`
unsubscribe(callback: (arg0: EntityTamedAfterEvent) => void): void
`

#### **Parameters**
- **callback**: (arg0: [*EntityTamedAfterEvent*](EntityTamedAfterEvent.md)) => *void*
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can be called in early-execution mode.
