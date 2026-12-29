---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/StartupEvent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# StartupEvent Class

## Properties

### **blockComponentRegistry**
`read-only blockComponentRegistry: BlockComponentRegistry;`

Type: [*BlockComponentRegistry*](BlockComponentRegistry.md)

Notes:
  - This property can be read in early-execution mode.

### **customCommandRegistry**
`read-only customCommandRegistry: CustomCommandRegistry;`

Type: [*CustomCommandRegistry*](CustomCommandRegistry.md)

Notes:
  - This property can be read in early-execution mode.

### **dimensionRegistry**
`read-only dimensionRegistry: DimensionRegistry;`

Type: [*DimensionRegistry*](DimensionRegistry.md)

Notes:
  - This property can be read in early-execution mode.

### **itemComponentRegistry**
`read-only itemComponentRegistry: ItemComponentRegistry;`

Type: [*ItemComponentRegistry*](ItemComponentRegistry.md)

Notes:
  - This property can be read in early-execution mode.

### **worldClockRegistry**
`read-only worldClockRegistry: WorldClockRegistry;`

Type: [*WorldClockRegistry*](WorldClockRegistry.md)

Notes:
  - This property can be read in early-execution mode.
