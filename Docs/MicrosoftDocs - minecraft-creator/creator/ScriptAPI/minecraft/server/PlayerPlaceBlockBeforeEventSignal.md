---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/PlayerPlaceBlockBeforeEventSignal.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# PlayerPlaceBlockBeforeEventSignal Class

> [!CAUTION]
> This class is still in pre-release.  Its signature may change or it may be removed in future releases.

Manages callbacks that are connected to before a block is placed by a player.

## Methods
- [subscribe](#subscribe)
- [unsubscribe](#unsubscribe)

### **subscribe**
`
subscribe(callback: (arg0: PlayerPlaceBlockBeforeEvent) => void, options?: BlockEventOptions): (arg0: PlayerPlaceBlockBeforeEvent) => void
`

Adds a callback that will be called before a block is placed by a player.

#### **Parameters**
- **callback**: (arg0: [*PlayerPlaceBlockBeforeEvent*](PlayerPlaceBlockBeforeEvent.md)) => *void*
  This closure is called with restricted-execution privilege.
- **options**?: [*BlockEventOptions*](BlockEventOptions.md) = `null`

**Returns** (arg0: [*PlayerPlaceBlockBeforeEvent*](PlayerPlaceBlockBeforeEvent.md)) => *void*
  The returned closure is called with restricted-execution privilege.
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can be called in early-execution mode.

### **unsubscribe**
`
unsubscribe(callback: (arg0: PlayerPlaceBlockBeforeEvent) => void): void
`

Removes a callback from being called before an block is placed by a player.

#### **Parameters**
- **callback**: (arg0: [*PlayerPlaceBlockBeforeEvent*](PlayerPlaceBlockBeforeEvent.md)) => *void*
  This closure is called with restricted-execution privilege.
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can be called in early-execution mode.
