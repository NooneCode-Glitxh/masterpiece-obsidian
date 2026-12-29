---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/Vector3LimitObservableValidator.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# Vector3LimitObservableValidator Class

Validates min/max limits of observable objects that support Vector3

## Properties

### **_isInteger**
`_isInteger?: boolean;`

Type: *boolean*

Notes:
  - This property can't be used in restricted-execution mode.

### **_max**
`_max: Partial<minecraftserver.Vector3>;`

Type: *Partial<minecraftserver.Vector3>*

Notes:
  - This property can't be used in restricted-execution mode.

### **_min**
`_min: Partial<minecraftserver.Vector3>;`

Type: *Partial<minecraftserver.Vector3>*

Notes:
  - This property can't be used in restricted-execution mode.

## Methods
- [constructor](#(constructor))
- [updateLimits](#updatelimits)
- [validate](#validate)

### **constructor**
`
new Vector3LimitObservableValidator(min: Partial<minecraftserver.Vector3>, max: Partial<minecraftserver.Vector3>, isInteger?: boolean)
`

Constructs a new instance of the `Vector3LimitObservableValidator` class

#### **Parameters**
- **min**: *Partial<minecraftserver.Vector3>*
- **max**: *Partial<minecraftserver.Vector3>*
- **isInteger**?: *boolean*

**Returns** *Vector3LimitObservableValidator*

### **updateLimits**
`
updateLimits(min: Partial<minecraftserver.Vector3>, max: Partial<minecraftserver.Vector3>): void
`

#### **Parameters**
- **min**: *Partial<minecraftserver.Vector3>*
- **max**: *Partial<minecraftserver.Vector3>*

**Returns** *void*

### **validate**
`
validate(newValue: minecraftserver.Vector3): minecraftserver.Vector3
`

#### **Parameters**
- **newValue**: *minecraftserver.Vector3*

**Returns** *minecraftserver.Vector3*
