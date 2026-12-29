---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/IEventToken.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# IEventToken Interface

Returned from an event subscription. Provides functionality for cleaning up listeners

## Methods
- [unsubscribe](#unsubscribe)

### **unsubscribe**
`
unsubscribe(): void
`

Removes registered listener from an event

**Returns** *void*
