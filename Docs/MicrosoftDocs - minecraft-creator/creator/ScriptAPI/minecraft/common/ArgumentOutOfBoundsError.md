---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/common/ArgumentOutOfBoundsError.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# ArgumentOutOfBoundsError Class

## Extends
- *Error*

This type of error is thrown when a parameter to a method or property is out of expected bounds.

## Properties

### **index**
`read-only index: number;`

Type: *number*

Notes:
  - This property can be read in early-execution mode.

### **maxValue**
`read-only maxValue?: number;`

Max expected value for the condition.

Type: *number*

Notes:
  - This property can be read in early-execution mode.

### **minValue**
`read-only minValue?: number;`

Min expected value for the condition.

Type: *number*

Notes:
  - This property can be read in early-execution mode.

### **value**
`read-only value?: number;`

Passed-in value for the argument.

Type: *number*

Notes:
  - This property can be read in early-execution mode.
