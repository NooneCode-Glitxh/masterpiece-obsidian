---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/NumberTaskPromise.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# NumberTaskPromise Class

## Extends
- [*TaskPromiseBase*](TaskPromiseBase.md)

Represents a cancellable Editor task that resolves with a numeric result.



## Properties

### **promise**
`read-only promise: Promise<number>;`

The promise that resolves with the task's numeric result. If cancellation is accepted, the promise rejects with a `TaskCancelledError`.



Type: Promise&lt;*number*&gt;
