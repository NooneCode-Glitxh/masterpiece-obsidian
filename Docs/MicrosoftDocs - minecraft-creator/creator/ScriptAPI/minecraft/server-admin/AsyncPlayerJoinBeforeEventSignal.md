---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-admin/AsyncPlayerJoinBeforeEventSignal.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# AsyncPlayerJoinBeforeEventSignal Class

## Methods
- [subscribe](#subscribe)
- [unsubscribe](#unsubscribe)

### **subscribe**
`
subscribe(callback: (arg0: AsyncPlayerJoinBeforeEvent) => Promise<void>): (arg0: AsyncPlayerJoinBeforeEvent) => Promise<void>
`

Add a callback that's ran before a player joins the world. This callback returns a promise and the player won't join until that promise is resolved. If the promise is not resolved within a reasonable time, the player joining will be rejected. If the player joining leaves/disconnects, then the event data's isValid will return false.

#### **Parameters**
- **callback**: (arg0: [*AsyncPlayerJoinBeforeEvent*](AsyncPlayerJoinBeforeEvent.md)) => Promise&lt;*void*&gt;

**Returns** (arg0: [*AsyncPlayerJoinBeforeEvent*](AsyncPlayerJoinBeforeEvent.md)) => Promise&lt;*void*&gt;

### **unsubscribe**
`
unsubscribe(callback: (arg0: AsyncPlayerJoinBeforeEvent) => Promise<void>): boolean
`

#### **Parameters**
- **callback**: (arg0: [*AsyncPlayerJoinBeforeEvent*](AsyncPlayerJoinBeforeEvent.md)) => Promise&lt;*void*&gt;

**Returns** *boolean*
