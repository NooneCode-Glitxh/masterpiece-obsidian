---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/debug-utilities/ProfilerErrorReason.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# ProfilerErrorReason Enumeration

Reasons that a script profiler operation can fail.

## Constants
### **CaptureSaveFailed**
`CaptureSaveFailed = "CaptureSaveFailed"`

Stopping the profiler did not produce any capture files, or at least one capture file could not be saved.
### **DebuggerUnavailable**
`DebuggerUnavailable = "DebuggerUnavailable"`

The server script debugger is unavailable.
### **LabelFailed**
`LabelFailed = "LabelFailed"`

The script runtime could not set the profiler label for the current invocation.
