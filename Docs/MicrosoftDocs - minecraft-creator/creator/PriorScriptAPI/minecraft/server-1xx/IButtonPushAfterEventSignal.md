---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/PriorScriptAPI/minecraft/server-1xx/IButtonPushAfterEventSignal.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# IButtonPushAfterEventSignal Class (Version 1.x.x)

> [!IMPORTANT]
> This documentation is for an older version of this module.

> [!CAUTION]
> This class is deprecated and will be removed in 2.0.0.

## Classes that extend IButtonPushAfterEventSignal
- [*ButtonPushAfterEventSignal*](ButtonPushAfterEventSignal.md)

Provides an adaptable interface for callers to subscribe to an event that fires when a button is pushed.

## Methods
- [subscribe](#subscribe)
- [unsubscribe](#unsubscribe)

### **subscribe**
`
subscribe(callback: (arg0: ButtonPushAfterEvent) => void): (arg0: ButtonPushAfterEvent) => void
`

Subscribes to the event.

#### **Parameters**
- **callback**: (arg0: [*ButtonPushAfterEvent*](ButtonPushAfterEvent.md)) => *void*

**Returns** (arg0: [*ButtonPushAfterEvent*](ButtonPushAfterEvent.md)) => *void*

> [!CAUTION]
> This function is deprecated and will be removed in 2.0.0.
  
Notes:
- This function can't be called in restricted-execution mode.

### **unsubscribe**
`
unsubscribe(callback: (arg0: ButtonPushAfterEvent) => void): void
`

Unsubscribes from the event.

#### **Parameters**
- **callback**: (arg0: [*ButtonPushAfterEvent*](ButtonPushAfterEvent.md)) => *void*

> [!CAUTION]
> This function is deprecated and will be removed in 2.0.0.
  
Notes:
- This function can't be called in restricted-execution mode.
