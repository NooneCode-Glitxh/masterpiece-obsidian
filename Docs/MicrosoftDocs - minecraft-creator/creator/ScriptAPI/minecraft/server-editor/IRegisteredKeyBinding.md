---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/IRegisteredKeyBinding.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# IRegisteredKeyBinding Interface

Key binding that is registered to an input context

## Properties

### **id**
`read-only id: string;`

Unique identifier for the binding.

Type: *string*

## Methods
- [getProcessingState](#getprocessingstate)
- [setProcessingState](#setprocessingstate)

### **getProcessingState**
`
getProcessingState(): KeyProcessingState
`

Returns current processing state of the binding.

**Returns** *KeyProcessingState*

### **setProcessingState**
`
setProcessingState(newState: KeyProcessingState | undefined): void
`

Updates how the key input will be processed for this binding. If undefined, it will be consumed.

#### **Parameters**
- **newState**: *KeyProcessingState* | *undefined*
  
  New binding processing state.

**Returns** *void*
