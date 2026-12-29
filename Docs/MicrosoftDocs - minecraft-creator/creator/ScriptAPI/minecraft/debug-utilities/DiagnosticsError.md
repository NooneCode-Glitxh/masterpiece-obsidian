---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/debug-utilities/DiagnosticsError.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# DiagnosticsError Class

## Extends
- *Error*

Error thrown by diagnostics operations such as registering or pushing stats to a view.

## Properties

### **reason**
`read-only reason: DiagnosticsErrorReason;`

The reason code explaining why this diagnostics error was thrown.

Type: [*DiagnosticsErrorReason*](DiagnosticsErrorReason.md)

Notes:
  - This property can be read in early-execution mode.
