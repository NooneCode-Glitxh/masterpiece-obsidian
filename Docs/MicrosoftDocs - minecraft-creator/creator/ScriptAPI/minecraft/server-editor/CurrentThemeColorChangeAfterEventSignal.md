---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/CurrentThemeColorChangeAfterEventSignal.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# CurrentThemeColorChangeAfterEventSignal Class

## Methods
- [subscribe](#subscribe)
- [unsubscribe](#unsubscribe)

### **subscribe**
`
subscribe(callback: (arg0: CurrentThemeColorChangeAfterEvent) => void): (arg0: CurrentThemeColorChangeAfterEvent) => void
`

#### **Parameters**
- **callback**: (arg0: [*CurrentThemeColorChangeAfterEvent*](CurrentThemeColorChangeAfterEvent.md)) => *void*

**Returns** (arg0: [*CurrentThemeColorChangeAfterEvent*](CurrentThemeColorChangeAfterEvent.md)) => *void*
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can be called in early-execution mode.

### **unsubscribe**
`
unsubscribe(callback: (arg0: CurrentThemeColorChangeAfterEvent) => void): void
`

#### **Parameters**
- **callback**: (arg0: [*CurrentThemeColorChangeAfterEvent*](CurrentThemeColorChangeAfterEvent.md)) => *void*
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can be called in early-execution mode.
