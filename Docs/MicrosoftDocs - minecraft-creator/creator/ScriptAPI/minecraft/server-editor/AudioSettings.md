---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/AudioSettings.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# AudioSettings Class

## Methods
- [get](#get)
- [getAll](#getall)
- [set](#set)
- [setAll](#setall)

### **get**
`
get(property: T): AudioSettingsPropertyTypeMap[T] | undefined
`

#### **Parameters**
- **property**: *T*

**Returns** *AudioSettingsPropertyTypeMap[T]* | *undefined*

### **getAll**
`
getAll(): AudioSettingsPropertyTypeMap
`

**Returns** *AudioSettingsPropertyTypeMap*

### **set**
`
set(property: T, value: AudioSettingsPropertyTypeMap[T]): void
`

#### **Parameters**
- **property**: *T*
- **value**: *AudioSettingsPropertyTypeMap[T]*

**Returns** *void*
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can throw errors.

### **setAll**
`
setAll(properties: AudioSettingsPropertyTypeMap): void
`

#### **Parameters**
- **properties**: *AudioSettingsPropertyTypeMap*

**Returns** *void*
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can throw errors.
