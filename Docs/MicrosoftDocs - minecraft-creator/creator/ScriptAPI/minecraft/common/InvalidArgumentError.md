---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/common/InvalidArgumentError.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# InvalidArgumentError Class

## Extends
- *Error*

Specifies that a passed-in argument to a method is not correct or allowed.

## Properties

### **index**
`read-only index: number;`

Index of the argument that is in error.

Type: *number*

Notes:
  - This property can be read in early-execution mode.

### **type**
`read-only type: InvalidArgumentErrorType;`

Type of the argument error.

Type: [*InvalidArgumentErrorType*](InvalidArgumentErrorType.md)

Notes:
  - This property can be read in early-execution mode.

## Methods
- [constructor](#constructor)

### **constructor**
`
new InvalidArgumentError(funcName: string, argTypeName: string, errorType: InvalidArgumentErrorType, argIndex?: number)
`

#### **Parameters**
- **funcName**: *string*
- **argTypeName**: *string*
- **errorType**: [*InvalidArgumentErrorType*](InvalidArgumentErrorType.md)
- **argIndex**?: *number* = ``

**Returns** [*InvalidArgumentError*](InvalidArgumentError.md)
