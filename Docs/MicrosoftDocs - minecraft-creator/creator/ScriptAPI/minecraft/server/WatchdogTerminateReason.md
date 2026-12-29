---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/WatchdogTerminateReason.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# WatchdogTerminateReason Enumeration

> [!CAUTION]
> This enum is still in pre-release.  Its signature may change or it may be removed in future releases.

An enumeration with the reason that a watchdog is deciding to terminate execution of a behavior packs' script.

## Constants
### **Hang**
`Hang = "Hang"`

Script runtime for a behavior pack is terminated due to non-responsiveness from script (a hang or infinite loop).
### **StackOverflow**
`StackOverflow = "StackOverflow"`

Script runtime for a behavior pack is terminated due to a stack overflow (a long, and potentially infinite) chain of function calls.
