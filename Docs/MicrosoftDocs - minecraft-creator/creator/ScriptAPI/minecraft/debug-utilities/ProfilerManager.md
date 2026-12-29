---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/debug-utilities/ProfilerManager.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# ProfilerManager Class

Manager for the profiler. Use the profilerManager object to emit messages and callback scopes into both engine profiler captures and active script CPU-profile captures. Native annotations use the engine profiler at the Dev annotation level..

## Properties

### **isProfilingActive**
`read-only isProfilingActive: boolean;`

true if a script CPU-profile capture is currently active, otherwise false.

Type: *boolean*

## Methods
- [profileMessage](#profilemessage)
- [profileScope](#profilescope)
- [startProfiler](#startprofiler)
- [stopProfiler](#stopprofiler)

### **profileMessage**
`
profileMessage(message: string): void
`

Emits a timestamped log message to the profiler. During an active script CPU-profile capture, this labels this native invocation's profiling node with the message. The script entry is a CPU-profile sample with an attributed time interval, not an instantaneous event. Repeated messages on the same stack can share a node.

#### **Parameters**
- **message**: *string*
  
  Non-empty diagnostic text without null characters.
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can throw errors.
  - Throws [*@minecraft/common.InvalidArgumentError*](../../../scriptapi/minecraft/common/InvalidArgumentError.md), [*ProfilerError*](ProfilerError.md)

### **profileScope**
`
profileScope(label: string, callback: () => void): void
`

Invokes the callback once synchronously inside a dynamically labeled engine profiler zone and, during an active script CPU-profile capture, a custom-labeled native frame. Sampled descendant calls remain under that label. The callback still executes when profiling is disabled. The scope ends when the callback returns or throws; promises and subsequently scheduled work are not included. JavaScript functions do not automatically become individual native profiler zones. Does not start a capture.

#### **Parameters**
- **label**: *string*
  
  Non-empty scope name used for display in the profiler for this scope. Duplicate names will use the same profiling node.
- **callback**: () => *void*
  
  Synchronous work to profile. Its return value is ignored.
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can throw errors.
  - Throws [*@minecraft/common.InvalidArgumentError*](../../../scriptapi/minecraft/common/InvalidArgumentError.md), [*ProfilerError*](ProfilerError.md)

### **startProfiler**
`
startProfiler(): void
`

Starts a script CPU-profile capture. Call stopProfiler to end the capture and save the recorded profile.
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can throw errors.
  - Throws [*@minecraft/common.InvalidArgumentError*](../../../scriptapi/minecraft/common/InvalidArgumentError.md), [*ProfilerError*](ProfilerError.md)

### **stopProfiler**
`
stopProfiler(): void
`

Stops the active script CPU-profile capture and saves the recorded profile in the profiles subdirectory of the game's logging directory.
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can throw errors.
  - Throws [*@minecraft/common.InvalidArgumentError*](../../../scriptapi/minecraft/common/InvalidArgumentError.md), [*ProfilerError*](ProfilerError.md)
