---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/Vector2LimitObservableValidator.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# Vector2LimitObservableValidator Class

Validates min/max limits of observable objects that support Vector2

## Properties

### **_isInteger**
`_isInteger?: boolean;`

Type: *boolean*

Notes:
  - This property can't be used in restricted-execution mode.

### **_max**
`_max: Partial<minecraftserver.Vector2>;`

Type: *Partial<minecraftserver.Vector2>*

Notes:
  - This property can't be used in restricted-execution mode.

### **_min**
`_min: Partial<minecraftserver.Vector2>;`

Type: *Partial<minecraftserver.Vector2>*

Notes:
  - This property can't be used in restricted-execution mode.

## Methods
- [constructor](#(constructor))
- [updateLimits](#updatelimits)
- [validate](#validate)

### **constructor**
`
new Vector2LimitObservableValidator(min: Partial<minecraftserver.Vector2>, max: Partial<minecraftserver.Vector2>, isInteger?: boolean)
`

Constructs a new instance of the `Vector2LimitObservableValidator` class

#### **Parameters**
- **min**: *Partial<minecraftserver.Vector2>*
- **max**: *Partial<minecraftserver.Vector2>*
- **isInteger**?: *boolean*

**Returns** *Vector2LimitObservableValidator*

### **updateLimits**
`
updateLimits(min: Partial<minecraftserver.Vector2>, max: Partial<minecraftserver.Vector2>): void
`

#### **Parameters**
- **min**: *Partial<minecraftserver.Vector2>*
- **max**: *Partial<minecraftserver.Vector2>*

**Returns** *void*

### **validate**
`
validate(newValue: minecraftserver.Vector2): minecraftserver.Vector2
`

#### **Parameters**
- **newValue**: *minecraftserver.Vector2*

**Returns** *minecraftserver.Vector2*
