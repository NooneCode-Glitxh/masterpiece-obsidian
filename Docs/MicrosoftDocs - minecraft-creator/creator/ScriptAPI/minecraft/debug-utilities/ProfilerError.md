---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/debug-utilities/ProfilerError.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# ProfilerError Class

## Extends
- *Error*

Error thrown when a script profiler operation fails. The reason property identifies the failure.

## Properties

### **reason**
`read-only reason: ProfilerErrorReason;`

Identifies why the script profiler operation failed.

Type: [*ProfilerErrorReason*](ProfilerErrorReason.md)

Notes:
  - This property can be read in early-execution mode.
