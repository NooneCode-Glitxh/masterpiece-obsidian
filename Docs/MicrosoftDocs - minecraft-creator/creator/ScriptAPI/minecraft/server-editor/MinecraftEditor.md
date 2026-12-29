---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/MinecraftEditor.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# MinecraftEditor Class

The MinecraftEditor class is a namespace container for Editor functionality which does not have any player context.

## Properties

### **afterEvents**
`read-only afterEvents: ProjectAfterEvents;`

Type: [*ProjectAfterEvents*](ProjectAfterEvents.md)

Notes:
  - This property can be read in early-execution mode.

### **constants**
`read-only constants: EditorConstants;`

Type: [*EditorConstants*](EditorConstants.md)

### **log**
`read-only log: Logger;`

A global instance of the log output class object.  This is not contextualized to any particular player, and any messages sent to this instance will be broadcast to all connected editor client sessions

Type: [*Logger*](Logger.md)

Notes:
  - This property can throw errors when used.

### **simulation**
`read-only simulation: SimulationState;`

Allows querying and modifying some properties of the simulation.

Type: [*SimulationState*](SimulationState.md)

### **worldGeneratorType**
`read-only worldGeneratorType?: WorldGeneratorType;`

Type: [*WorldGeneratorType*](WorldGeneratorType.md)
