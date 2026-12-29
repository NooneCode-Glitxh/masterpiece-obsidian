---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/BlockIdentifierObservableValidator.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# BlockIdentifierObservableValidator Class

Validates observable objects that support string as BlockType

## Properties

### **_defaultValue**
`_defaultValue: string;`

Type: *string*

Notes:
  - This property can't be used in restricted-execution mode.

### **defaultValue**
`read-only defaultValue: string;`

Type: *string*

## Methods
- [constructor](#(constructor))
- [validate](#validate)

### **constructor**
`
new BlockIdentifierObservableValidator(defaultName: string)
`

Constructs a new instance of the `BlockIdentifierObservableValidator` class

#### **Parameters**
- **defaultName**: *string*

**Returns** *BlockIdentifierObservableValidator*

### **validate**
`
validate(newValue: string): string
`

#### **Parameters**
- **newValue**: *string*

**Returns** *string*
