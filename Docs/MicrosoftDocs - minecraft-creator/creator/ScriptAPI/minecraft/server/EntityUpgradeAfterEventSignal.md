---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/EntityUpgradeAfterEventSignal.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# EntityUpgradeAfterEventSignal Class

Contains event registration related to firing of a data driven entity version upgrade.

## Methods
- [subscribe](#subscribe)
- [unsubscribe](#unsubscribe)

### **subscribe**
`
subscribe(callback: (arg0: EntityUpgradeAfterEvent) => void, options?: EntityDataDrivenTriggerEventOptions): (arg0: EntityUpgradeAfterEvent) => void
`

Adds a callback that will be called after a data driven entity version upgrade is triggered.

#### **Parameters**
- **callback**: (arg0: [*EntityUpgradeAfterEvent*](EntityUpgradeAfterEvent.md)) => *void*
- **options**?: [*EntityDataDrivenTriggerEventOptions*](EntityDataDrivenTriggerEventOptions.md) = `null`

**Returns** (arg0: [*EntityUpgradeAfterEvent*](EntityUpgradeAfterEvent.md)) => *void*
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can be called in early-execution mode.

### **unsubscribe**
`
unsubscribe(callback: (arg0: EntityUpgradeAfterEvent) => void): void
`

Removes a callback that will be called after a data driven entity version upgrade is triggered.

#### **Parameters**
- **callback**: (arg0: [*EntityUpgradeAfterEvent*](EntityUpgradeAfterEvent.md)) => *void*
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can be called in early-execution mode.
