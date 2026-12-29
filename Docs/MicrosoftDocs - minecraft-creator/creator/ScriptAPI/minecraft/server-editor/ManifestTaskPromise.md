---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/ManifestTaskPromise.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# ManifestTaskPromise Class

## Extends
- [*TaskPromiseBase*](TaskPromiseBase.md)

Represents a cancellable Editor task that resolves with a block utility manifest.



## Properties

### **promise**
`read-only promise: Promise<BlockUtilityManifest>;`

The promise that resolves with the task's block utility manifest. If cancellation is accepted, the promise rejects with a `TaskCancelledError`.



Type: Promise&lt;[*BlockUtilityManifest*](BlockUtilityManifest.md)&gt;
