---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/debug-utilities/DiagnosticsErrorReason.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# DiagnosticsErrorReason Enumeration

Reason codes for errors thrown by DiagnosticsManager and DiagnosticsView operations.

## Constants
### **AlreadyRegistered**
`AlreadyRegistered = "AlreadyRegistered"`

Indicates that the view or stat has already been registered.
### **InvalidData**
`InvalidData = "InvalidData"`

Indicates an issue with the stats data pushed to the view, see message for details.
### **InvalidName**
`InvalidName = "InvalidName"`

Indicates that the view or stat name is invalid (likely the name is empty).
