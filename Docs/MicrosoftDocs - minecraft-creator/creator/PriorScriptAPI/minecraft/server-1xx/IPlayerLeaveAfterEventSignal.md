---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/PriorScriptAPI/minecraft/server-1xx/IPlayerLeaveAfterEventSignal.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# IPlayerLeaveAfterEventSignal Class (Version 1.x.x)

> [!IMPORTANT]
> This documentation is for an older version of this module.

> [!CAUTION]
> This class is deprecated and will be removed in 2.0.0.

## Classes that extend IPlayerLeaveAfterEventSignal
- [*PlayerLeaveAfterEventSignal*](PlayerLeaveAfterEventSignal.md)

Provides an adaptable interface for callers to subscribe to an event that fires after a player leaves a world.

## Methods
- [subscribe](#subscribe)
- [unsubscribe](#unsubscribe)

### **subscribe**
`
subscribe(callback: (arg0: PlayerLeaveAfterEvent) => void): (arg0: PlayerLeaveAfterEvent) => void
`

Subscribes to the event.

#### **Parameters**
- **callback**: (arg0: [*PlayerLeaveAfterEvent*](PlayerLeaveAfterEvent.md)) => *void*

**Returns** (arg0: [*PlayerLeaveAfterEvent*](PlayerLeaveAfterEvent.md)) => *void*

> [!CAUTION]
> This function is deprecated and will be removed in 2.0.0.
  
Notes:
- This function can't be called in restricted-execution mode.

### **unsubscribe**
`
unsubscribe(callback: (arg0: PlayerLeaveAfterEvent) => void): void
`

Unsubscribes from the event.

#### **Parameters**
- **callback**: (arg0: [*PlayerLeaveAfterEvent*](PlayerLeaveAfterEvent.md)) => *void*

> [!CAUTION]
> This function is deprecated and will be removed in 2.0.0.
  
Notes:
- This function can't be called in restricted-execution mode.
