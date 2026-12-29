---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/TransactionHandler.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# TransactionHandler Class

## Properties

### **id**
`read-only id: string;`

Type: *string*

## Methods
- [addUserDefinedOperationHandler](#adduserdefinedoperationhandler)
- [addVolumeListOperationHandler](#addvolumelistoperationhandler)
- [isValid](#isvalid)
- [unregister](#unregister)

### **addUserDefinedOperationHandler**
`
addUserDefinedOperationHandler(payloadClosure: (arg0: string) => void): UserDefinedTransactionOperationHandler
`

#### **Parameters**
- **payloadClosure**: (arg0: *string*) => *void*

**Returns** [*UserDefinedTransactionOperationHandler*](UserDefinedTransactionOperationHandler.md)
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can throw errors.

### **addVolumeListOperationHandler**
`
addVolumeListOperationHandler(closure: (arg0: RelativeVolumeListBlockVolume[]) => void): VolumeListTransactionOperationHandler
`

#### **Parameters**
- **closure**: (arg0: [*RelativeVolumeListBlockVolume*](RelativeVolumeListBlockVolume.md)[]) => *void*

**Returns** [*VolumeListTransactionOperationHandler*](VolumeListTransactionOperationHandler.md)
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can throw errors.

### **isValid**
`
isValid(): boolean
`

**Returns** *boolean*

### **unregister**
`
unregister(): void
`
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can throw errors.
