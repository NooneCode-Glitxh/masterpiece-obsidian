---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/NumberLimitObservableValidator.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# NumberLimitObservableValidator Class

Validates min/max limits of observable objects that support number

## Properties

### **_isInteger**
`_isInteger?: boolean;`

Type: *boolean*

Notes:
  - This property can't be used in restricted-execution mode.

### **_max**
`_max?: number;`

Type: *number*

Notes:
  - This property can't be used in restricted-execution mode.

### **_min**
`_min?: number;`

Type: *number*

Notes:
  - This property can't be used in restricted-execution mode.

## Methods
- [constructor](#(constructor))
- [updateLimits](#updatelimits)
- [validate](#validate)

### **constructor**
`
new NumberLimitObservableValidator(min: number | undefined, max: number | undefined, isInteger?: boolean)
`

Constructs a new instance of the `NumberLimitObservableValidator` class

#### **Parameters**
- **min**: *number* | *undefined*
- **max**: *number* | *undefined*
- **isInteger**?: *boolean*

**Returns** *NumberLimitObservableValidator*

### **updateLimits**
`
updateLimits(min: number | undefined, max: number | undefined): void
`

#### **Parameters**
- **min**: *number* | *undefined*
- **max**: *number* | *undefined*

**Returns** *void*

### **validate**
`
validate(newValue: number): number
`

#### **Parameters**
- **newValue**: *number*

**Returns** *number*
