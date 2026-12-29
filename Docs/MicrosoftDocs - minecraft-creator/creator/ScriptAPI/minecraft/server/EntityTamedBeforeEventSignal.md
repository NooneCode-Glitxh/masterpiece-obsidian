---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/EntityTamedBeforeEventSignal.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# EntityTamedBeforeEventSignal Class

Manages callbacks that are connected to before an entity is tamed.

## Methods
- [subscribe](#subscribe)
- [unsubscribe](#unsubscribe)

### **subscribe**
`
subscribe(callback: (arg0: EntityTamedBeforeEvent) => void, options?: EntityTamedEventOptions): (arg0: EntityTamedBeforeEvent) => void
`

#### **Parameters**
- **callback**: (arg0: [*EntityTamedBeforeEvent*](EntityTamedBeforeEvent.md)) => *void*
  This closure is called with restricted-execution privilege.
- **options**?: [*EntityTamedEventOptions*](EntityTamedEventOptions.md) = `null`

**Returns** (arg0: [*EntityTamedBeforeEvent*](EntityTamedBeforeEvent.md)) => *void*
  The returned closure is called with restricted-execution privilege.
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can be called in early-execution mode.

### **unsubscribe**
`
unsubscribe(callback: (arg0: EntityTamedBeforeEvent) => void): void
`

#### **Parameters**
- **callback**: (arg0: [*EntityTamedBeforeEvent*](EntityTamedBeforeEvent.md)) => *void*
  This closure is called with restricted-execution privilege.
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can be called in early-execution mode.
