---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/PriorScriptAPI/minecraft/server-1xx/PlayerPlaceBlockAfterEventSignal.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# PlayerPlaceBlockAfterEventSignal Class (Version 1.x.x)

> [!IMPORTANT]
> This documentation is for an older version of this module. Go to the latest documentation [*here*](../../../scriptapi/minecraft/server/PlayerPlaceBlockAfterEventSignal.md).

Manages callbacks that are connected to when a block is placed by a player.

## Methods
- [subscribe](#subscribe)
- [unsubscribe](#unsubscribe)

### **subscribe**
`
subscribe(callback: (arg0: PlayerPlaceBlockAfterEvent) => void, options?: BlockEventOptions): (arg0: PlayerPlaceBlockAfterEvent) => void
`

Adds a callback that will be called when a block is placed by a player.

#### **Parameters**
- **callback**: (arg0: [*PlayerPlaceBlockAfterEvent*](PlayerPlaceBlockAfterEvent.md)) => *void*
- **options**?: [*BlockEventOptions*](BlockEventOptions.md) = `null`

**Returns** (arg0: [*PlayerPlaceBlockAfterEvent*](PlayerPlaceBlockAfterEvent.md)) => *void*
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can be called in early-execution mode.

### **unsubscribe**
`
unsubscribe(callback: (arg0: PlayerPlaceBlockAfterEvent) => void): void
`

Removes a callback from being called when an block is placed by a player.

#### **Parameters**
- **callback**: (arg0: [*PlayerPlaceBlockAfterEvent*](PlayerPlaceBlockAfterEvent.md)) => *void*
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can be called in early-execution mode.
