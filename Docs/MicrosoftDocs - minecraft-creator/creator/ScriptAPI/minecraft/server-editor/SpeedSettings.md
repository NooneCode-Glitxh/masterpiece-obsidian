---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/SpeedSettings.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# SpeedSettings Class

## Methods
- [get](#get)
- [getAll](#getall)
- [set](#set)
- [setAll](#setall)

### **get**
`
get(property: T): SpeedSettingsPropertyTypeMap[T] | undefined
`

#### **Parameters**
- **property**: *T*

**Returns** *SpeedSettingsPropertyTypeMap[T]* | *undefined*

### **getAll**
`
getAll(): SpeedSettingsPropertyTypeMap
`

**Returns** *SpeedSettingsPropertyTypeMap*

### **set**
`
set(property: T, value: SpeedSettingsPropertyTypeMap[T]): void
`

#### **Parameters**
- **property**: *T*
- **value**: *SpeedSettingsPropertyTypeMap[T]*

**Returns** *void*
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can throw errors.

### **setAll**
`
setAll(properties: SpeedSettingsPropertyTypeMap): void
`

#### **Parameters**
- **properties**: *SpeedSettingsPropertyTypeMap*

**Returns** *void*
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can throw errors.
