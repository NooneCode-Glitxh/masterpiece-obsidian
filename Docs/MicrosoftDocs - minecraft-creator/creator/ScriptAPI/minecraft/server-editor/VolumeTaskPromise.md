---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/VolumeTaskPromise.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# VolumeTaskPromise Class

## Extends
- [*TaskPromiseBase*](TaskPromiseBase.md)

Represents a cancellable Editor task that resolves with a relative-volume result.



## Properties

### **promise**
`read-only promise: Promise<RelativeVolumeListBlockVolume>;`

The promise that resolves with the task's relative-volume result. If cancellation is accepted, the promise rejects with a `TaskCancelledError`.



Type: Promise&lt;[*RelativeVolumeListBlockVolume*](RelativeVolumeListBlockVolume.md)&gt;
