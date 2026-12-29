---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/VoidTaskPromise.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# VoidTaskPromise Class

## Extends
- [*TaskPromiseBase*](TaskPromiseBase.md)

Represents a cancellable Editor task that does not produce a result value.



## Properties

### **promise**
`read-only promise: Promise<void>;`

The promise that resolves when the task completes. If cancellation is accepted, the promise rejects with a `TaskCancelledError`.



Type: Promise&lt;*void*&gt;
