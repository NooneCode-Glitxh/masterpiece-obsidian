---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/PriorScriptAPI/minecraft/server-1xx/ProjectileHitEntityAfterEventSignal.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# ProjectileHitEntityAfterEventSignal Class (Version 1.x.x)

> [!IMPORTANT]
> This documentation is for an older version of this module. Go to the latest documentation [*here*](../../../scriptapi/minecraft/server/ProjectileHitEntityAfterEventSignal.md).

Manages callbacks that are connected to when a projectile hits an entity.

## Methods
- [subscribe](#subscribe)
- [unsubscribe](#unsubscribe)

### **subscribe**
`
subscribe(callback: (arg0: ProjectileHitEntityAfterEvent) => void): (arg0: ProjectileHitEntityAfterEvent) => void
`

Adds a callback that will be called when a projectile hits an entity.

#### **Parameters**
- **callback**: (arg0: [*ProjectileHitEntityAfterEvent*](ProjectileHitEntityAfterEvent.md)) => *void*

**Returns** (arg0: [*ProjectileHitEntityAfterEvent*](ProjectileHitEntityAfterEvent.md)) => *void*
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can be called in early-execution mode.

### **unsubscribe**
`
unsubscribe(callback: (arg0: ProjectileHitEntityAfterEvent) => void): void
`

Removes a callback from being called when a projectile hits an entity.

#### **Parameters**
- **callback**: (arg0: [*ProjectileHitEntityAfterEvent*](ProjectileHitEntityAfterEvent.md)) => *void*
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can be called in early-execution mode.
