---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/CustomCommandErrorReason.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# CustomCommandErrorReason Enumeration

Reason why custom command registration failed.

## Constants
### **AlreadyRegistered**
`AlreadyRegistered = "AlreadyRegistered"`

Command name already registered.
### **EnumDependencyMissing**
`EnumDependencyMissing = "EnumDependencyMissing"`

Custom Command references an enum that has not been registered.
### **NamespaceMismatch**
`NamespaceMismatch = "NamespaceMismatch"`

Supplied Custom Command namespace does not match previous registrations for this add-on.
### **ParameterLimit**
`ParameterLimit = "ParameterLimit"`

Too many command parameters defined in CustomCommand.
### **RegistryInvalid**
`RegistryInvalid = "RegistryInvalid"`

Custom command registry can not be accessed after world initialized event.
### **RegistryReadOnly**
`RegistryReadOnly = "RegistryReadOnly"`

Command parameters cannot be redefined during reload. Only the script closure itself can be changed.
### **UnexpectedEnumName**
`UnexpectedEnumName = "UnexpectedEnumName"`

Non enum type command parameters cannot use enumName.
