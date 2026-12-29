---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/SimulationState.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# SimulationState Class

Responsible for querying and modifying various properties of the simulation.

## Methods
- [isPaused](#ispaused)
- [setPaused](#setpaused)

### **isPaused**
`
isPaused(): boolean
`

Returns `true` if mob simulation is paused.

**Returns** *boolean*

### **setPaused**
`
setPaused(isPaused: boolean): void
`

Sets the state of mob simulation.  If set to `true`, mobs are paused.

#### **Parameters**
- **isPaused**: *boolean*
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can throw errors.
