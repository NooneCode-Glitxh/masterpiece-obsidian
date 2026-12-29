---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-gametest/GameTestError.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# GameTestError Class

## Extends
- *Error*

## Properties

### **context**
`read-only context?: GameTestErrorContext;`

Type: [*GameTestErrorContext*](GameTestErrorContext.md)

Notes:
  - This property can be read in early-execution mode.

### **messageParameters**
`read-only messageParameters: string[];`

Type: *string*[]

Notes:
  - This property can be read in early-execution mode.

### **type**
`read-only type: GameTestErrorType;`

Type: [*GameTestErrorType*](GameTestErrorType.md)

Notes:
  - This property can be read in early-execution mode.
