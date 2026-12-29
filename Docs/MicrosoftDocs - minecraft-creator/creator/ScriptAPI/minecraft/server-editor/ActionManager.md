---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/ActionManager.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# ActionManager Interface

Binds actions to the client and manages their lifetime. Action managers are managed on a per player basis since client side UI is per player.

## Methods
- [createAction](#createaction)

### **createAction**
`
createAction(rawAction: T): RegisteredAction<T>
`

Creates an action and registers it on the client

#### **Parameters**
- **rawAction**: *T*
  
  The raw action to create. See ActionTypes for supported parameters

**Returns** *RegisteredAction<T>*
