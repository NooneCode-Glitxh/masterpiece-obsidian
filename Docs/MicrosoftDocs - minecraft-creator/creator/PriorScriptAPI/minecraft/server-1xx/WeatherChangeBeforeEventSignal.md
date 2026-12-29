---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/PriorScriptAPI/minecraft/server-1xx/WeatherChangeBeforeEventSignal.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# WeatherChangeBeforeEventSignal Class (Version 1.x.x)

> [!IMPORTANT]
> This documentation is for an older version of this module. Go to the latest documentation [*here*](../../../scriptapi/minecraft/server/WeatherChangeBeforeEventSignal.md).

Manages callbacks that are connected to before weather changing.

## Methods
- [subscribe](#subscribe)
- [unsubscribe](#unsubscribe)

### **subscribe**
`
subscribe(callback: (arg0: WeatherChangeBeforeEvent) => void): (arg0: WeatherChangeBeforeEvent) => void
`

Adds a callback that will be called before weather changes.

#### **Parameters**
- **callback**: (arg0: [*WeatherChangeBeforeEvent*](WeatherChangeBeforeEvent.md)) => *void*
  This closure is called with restricted-execution privilege.

**Returns** (arg0: [*WeatherChangeBeforeEvent*](WeatherChangeBeforeEvent.md)) => *void*
  The returned closure is called with restricted-execution privilege.
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can be called in early-execution mode.

### **unsubscribe**
`
unsubscribe(callback: (arg0: WeatherChangeBeforeEvent) => void): void
`

Removes a callback from being called before weather changes.

#### **Parameters**
- **callback**: (arg0: [*WeatherChangeBeforeEvent*](WeatherChangeBeforeEvent.md)) => *void*
  This closure is called with restricted-execution privilege.
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can be called in early-execution mode.
