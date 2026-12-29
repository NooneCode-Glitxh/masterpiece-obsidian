---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/PriorScriptAPI/minecraft/server-1xx/PlayerInputPermissionCategoryChangeAfterEventSignal.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# PlayerInputPermissionCategoryChangeAfterEventSignal Class (Version 1.x.x)

> [!IMPORTANT]
> This documentation is for an older version of this module. Go to the latest documentation [*here*](../../../scriptapi/minecraft/server/PlayerInputPermissionCategoryChangeAfterEventSignal.md).

Manages callbacks that are connected to after a players input permissions change.

## Methods
- [subscribe](#subscribe)
- [unsubscribe](#unsubscribe)

### **subscribe**
`
subscribe(callback: (arg0: PlayerInputPermissionCategoryChangeAfterEvent) => void): (arg0: PlayerInputPermissionCategoryChangeAfterEvent) => void
`

Adds a callback that will be called after a players input permissions change.

#### **Parameters**
- **callback**: (arg0: [*PlayerInputPermissionCategoryChangeAfterEvent*](PlayerInputPermissionCategoryChangeAfterEvent.md)) => *void*

**Returns** (arg0: [*PlayerInputPermissionCategoryChangeAfterEvent*](PlayerInputPermissionCategoryChangeAfterEvent.md)) => *void*
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can be called in early-execution mode.

### **unsubscribe**
`
unsubscribe(callback: (arg0: PlayerInputPermissionCategoryChangeAfterEvent) => void): void
`

Removes a callback from being called after a players input permissions change.

#### **Parameters**
- **callback**: (arg0: [*PlayerInputPermissionCategoryChangeAfterEvent*](PlayerInputPermissionCategoryChangeAfterEvent.md)) => *void*
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can be called in early-execution mode.
