---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/PriorScriptAPI/minecraft/server-1xx/GameRuleChangeAfterEventSignal.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# GameRuleChangeAfterEventSignal Class (Version 1.x.x)

> [!IMPORTANT]
> This documentation is for an older version of this module. Go to the latest documentation [*here*](../../../scriptapi/minecraft/server/GameRuleChangeAfterEventSignal.md).

Manages callbacks that are connected to when a world.gameRules property has changed.

## Methods
- [subscribe](#subscribe)
- [unsubscribe](#unsubscribe)

### **subscribe**
`
subscribe(callback: (arg0: GameRuleChangeAfterEvent) => void): (arg0: GameRuleChangeAfterEvent) => void
`

Adds a callback that will be called when a world.gameRules property is changed.

#### **Parameters**
- **callback**: (arg0: [*GameRuleChangeAfterEvent*](GameRuleChangeAfterEvent.md)) => *void*

**Returns** (arg0: [*GameRuleChangeAfterEvent*](GameRuleChangeAfterEvent.md)) => *void*
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can be called in early-execution mode.

### **unsubscribe**
`
unsubscribe(callback: (arg0: GameRuleChangeAfterEvent) => void): void
`

Removes a callback from being called when a world.gameRules property is changed.

#### **Parameters**
- **callback**: (arg0: [*GameRuleChangeAfterEvent*](GameRuleChangeAfterEvent.md)) => *void*
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can be called in early-execution mode.
