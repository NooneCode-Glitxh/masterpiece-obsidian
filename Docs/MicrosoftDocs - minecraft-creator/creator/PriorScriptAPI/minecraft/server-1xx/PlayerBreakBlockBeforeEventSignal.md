---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/PriorScriptAPI/minecraft/server-1xx/PlayerBreakBlockBeforeEventSignal.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# PlayerBreakBlockBeforeEventSignal Class (Version 1.x.x)

> [!IMPORTANT]
> This documentation is for an older version of this module. Go to the latest documentation [*here*](../../../scriptapi/minecraft/server/PlayerBreakBlockBeforeEventSignal.md).

Manages callbacks that are connected to before a player breaks a block.

## Methods
- [subscribe](#subscribe)
- [unsubscribe](#unsubscribe)

### **subscribe**
`
subscribe(callback: (arg0: PlayerBreakBlockBeforeEvent) => void, options?: BlockEventOptions): (arg0: PlayerBreakBlockBeforeEvent) => void
`

Adds a callback that will be called before a block is broken by a player.

#### **Parameters**
- **callback**: (arg0: [*PlayerBreakBlockBeforeEvent*](PlayerBreakBlockBeforeEvent.md)) => *void*
  This closure is called with restricted-execution privilege.
- **options**?: [*BlockEventOptions*](BlockEventOptions.md) = `null`

**Returns** (arg0: [*PlayerBreakBlockBeforeEvent*](PlayerBreakBlockBeforeEvent.md)) => *void*
  The returned closure is called with restricted-execution privilege.
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can be called in early-execution mode.

### **unsubscribe**
`
unsubscribe(callback: (arg0: PlayerBreakBlockBeforeEvent) => void): void
`

Removes a callback from being called before a player breaks a block.

#### **Parameters**
- **callback**: (arg0: [*PlayerBreakBlockBeforeEvent*](PlayerBreakBlockBeforeEvent.md)) => *void*
  This closure is called with restricted-execution privilege.
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can be called in early-execution mode.
