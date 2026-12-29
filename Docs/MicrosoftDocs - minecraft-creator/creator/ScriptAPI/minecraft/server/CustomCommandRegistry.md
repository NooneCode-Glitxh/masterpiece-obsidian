---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/CustomCommandRegistry.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# CustomCommandRegistry Class

Provides the functionality for registering custom commands.

## Methods
- [registerCommand](#registercommand)
- [registerEnum](#registerenum)

### **registerCommand**
`
registerCommand(customCommand: CustomCommand, callback: (arg0: CustomCommandOrigin, arg1: any[]) => (CustomCommandResult | undefined)): void
`

Registers a custom command that when executed triggers a script callback.

#### **Parameters**
- **customCommand**: *CustomCommand*
- **callback**: (arg0: *CustomCommandOrigin*, arg1: *any*[]) => (*CustomCommandResult* | *undefined*)
  
  The callback triggered when the command executes.

**Returns** *void*
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can be called in early-execution mode.
- This function can throw errors.
  - Throws [*CustomCommandError*](CustomCommandError.md), [*@minecraft/common.EngineError*](../../../scriptapi/minecraft/common/EngineError.md), [*NamespaceNameError*](NamespaceNameError.md), [*RawMessageError*](RawMessageError.md)

### **registerEnum**
`
registerEnum(name: string, values: string[]): void
`

Registers a custom command enum.

#### **Parameters**
- **name**: *string*
- **values**: *string*[]
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can be called in early-execution mode.
- This function can throw errors.
  - Throws [*CustomCommandError*](CustomCommandError.md), [*@minecraft/common.EngineError*](../../../scriptapi/minecraft/common/EngineError.md), [*NamespaceNameError*](NamespaceNameError.md), [*RawMessageError*](RawMessageError.md)
