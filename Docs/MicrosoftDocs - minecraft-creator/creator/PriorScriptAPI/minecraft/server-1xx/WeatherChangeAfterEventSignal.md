---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/PriorScriptAPI/minecraft/server-1xx/WeatherChangeAfterEventSignal.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# WeatherChangeAfterEventSignal Class (Version 1.x.x)

> [!IMPORTANT]
> This documentation is for an older version of this module. Go to the latest documentation [*here*](../../../scriptapi/minecraft/server/WeatherChangeAfterEventSignal.md).

Manages callbacks that are connected to weather changing.

## Methods
- [subscribe](#subscribe)
- [unsubscribe](#unsubscribe)

### **subscribe**
`
subscribe(callback: (arg0: WeatherChangeAfterEvent) => void): (arg0: WeatherChangeAfterEvent) => void
`

Adds a callback that will be called when weather changes.

#### **Parameters**
- **callback**: (arg0: [*WeatherChangeAfterEvent*](WeatherChangeAfterEvent.md)) => *void*

**Returns** (arg0: [*WeatherChangeAfterEvent*](WeatherChangeAfterEvent.md)) => *void*
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can be called in early-execution mode.

### **unsubscribe**
`
unsubscribe(callback: (arg0: WeatherChangeAfterEvent) => void): void
`

Removes a callback from being called when weather changes.

#### **Parameters**
- **callback**: (arg0: [*WeatherChangeAfterEvent*](WeatherChangeAfterEvent.md)) => *void*
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can be called in early-execution mode.
