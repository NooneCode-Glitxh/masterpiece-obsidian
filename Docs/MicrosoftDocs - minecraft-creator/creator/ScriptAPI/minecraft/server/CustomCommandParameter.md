---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/CustomCommandParameter.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# CustomCommandParameter Interface

Definition for each parameter expected by the custom command.

## Properties

::: moniker range="=minecraft-bedrock-experimental"
### **enumName**
`enumName?: string;`

Can be used to reference the enum name when [*@minecraft/server.CustomCommandParamType*](../../../scriptapi/minecraft/server/CustomCommandParamType.md) is 'Enum'. Allows the parameter name to be different from the enum name.

Type: *string*

> [!CAUTION]
> This property is still in pre-release.  Its signature may change or it may be removed in future releases.
::: moniker-end

### **name**
`name: string;`

The name of parameter as it appears on the command line.

Type: *string*

### **type**
`type: CustomCommandParamType;`

The data type of the parameter.

Type: [*CustomCommandParamType*](CustomCommandParamType.md)
