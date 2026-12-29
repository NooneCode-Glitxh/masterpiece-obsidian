---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/EntityVisibilityRules.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# EntityVisibilityRules Interface

Controls when a waypoint is visible based on the state of the entity it tracks. These rules allow filtering waypoint visibility by entity conditions like sneaking, invisibility, and death state.

## Properties

### **showDead**
`showDead?: boolean;`

Controls whether the waypoint is shown when the tracked entity is dead. If undefined, defaults to true.

Type: *boolean*

### **showInvisible**
`showInvisible?: boolean;`

Controls whether the waypoint is shown when the tracked entity is invisible. If undefined, defaults to true.

Type: *boolean*

### **showSneaking**
`showSneaking?: boolean;`

Controls whether the waypoint is shown when the tracked entity is sneaking. If undefined, defaults to true.

Type: *boolean*
