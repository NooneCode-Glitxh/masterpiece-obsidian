---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/TaskPromiseBase.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# TaskPromiseBase Class

## Classes that extend TaskPromiseBase
- [*ManifestTaskPromise*](ManifestTaskPromise.md)
- [*NumberTaskPromise*](NumberTaskPromise.md)
- [*VoidTaskPromise*](VoidTaskPromise.md)
- [*VolumeTaskPromise*](VolumeTaskPromise.md)

Provides shared cancellation controls for an asynchronous Editor task. Calling `cancel` requests cancellation; when cancellation is accepted, `cancelled` becomes true and the task promise rejects with a `TaskCancelledError` when the coroutine scheduler next processes the task. Cancellation does not undo changes that the task already applied.



## Properties

### **cancelled**
`read-only cancelled: boolean;`

Whether cancellation was accepted for the task.



Type: *boolean*

### **progress**
`read-only progress: number;`

The current normalized task progress from 0 to 1. Task groups report the average progress of their constituent tasks. Successful tasks report 1 after settlement; failed or cancelled tasks retain their last observed progress.



Type: *number*

## Methods
- [cancel](#cancel)

### **cancel**
`
cancel(): void
`

Requests cancellation of the task. Calling this method more than once, or after the task has settled, has no effect.


  
Notes:
- This function can't be called in restricted-execution mode.
