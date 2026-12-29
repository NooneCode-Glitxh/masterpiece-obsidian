---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/EntityHealBeforeEventSignal.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# EntityHealBeforeEventSignal Class

Manages callbacks that are connected to when an entity will be healed.

## Methods
- [subscribe](#subscribe)
- [unsubscribe](#unsubscribe)

### **subscribe**
`
subscribe(callback: (arg0: EntityHealBeforeEvent) => void, options?: EntityHealEventOptions): (arg0: EntityHealBeforeEvent) => void
`

Adds a callback that will be called when an entity will be healed.

#### **Parameters**
- **callback**: (arg0: [*EntityHealBeforeEvent*](EntityHealBeforeEvent.md)) => *void*
  This closure is called with restricted-execution privilege.
- **options**?: [*EntityHealEventOptions*](EntityHealEventOptions.md) = `null`

**Returns** (arg0: [*EntityHealBeforeEvent*](EntityHealBeforeEvent.md)) => *void*
  The returned closure is called with restricted-execution privilege.
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can be called in early-execution mode.

### **unsubscribe**
`
unsubscribe(callback: (arg0: EntityHealBeforeEvent) => void): void
`

Removes a callback from being called when an entity will be healed.

#### **Parameters**
- **callback**: (arg0: [*EntityHealBeforeEvent*](EntityHealBeforeEvent.md)) => *void*
  This closure is called with restricted-execution privilege.
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can be called in early-execution mode.
