---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/ClipboardChangeAfterEventSignal.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# ClipboardChangeAfterEventSignal Class

## Methods
- [subscribe](#subscribe)
- [unsubscribe](#unsubscribe)

### **subscribe**
`
subscribe(callback: (arg0: ClipboardChangeAfterEvent) => void): (arg0: ClipboardChangeAfterEvent) => void
`

#### **Parameters**
- **callback**: (arg0: [*ClipboardChangeAfterEvent*](ClipboardChangeAfterEvent.md)) => *void*

**Returns** (arg0: [*ClipboardChangeAfterEvent*](ClipboardChangeAfterEvent.md)) => *void*
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can be called in early-execution mode.

### **unsubscribe**
`
unsubscribe(callback: (arg0: ClipboardChangeAfterEvent) => void): void
`

#### **Parameters**
- **callback**: (arg0: [*ClipboardChangeAfterEvent*](ClipboardChangeAfterEvent.md)) => *void*
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can be called in early-execution mode.
