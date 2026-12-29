---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/KeyProcessingState.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# KeyProcessingState Enumeration

Determines how key binding should be processed to fire actions

## Constants
### **Consume**
`Consume = 0`

Consume key input event and prevent propagation
### **Passthrough**
`Passthrough = 1`

Pass key input event to parent context after processing it
### **Disabled**
`Disabled = 2`

Skip key input event processing
