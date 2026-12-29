---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/Extension.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# Extension Class

Editor Extensions are the basis for all player specific, editor specific functionality within the game.  Almost all editor functionality is exported and available within the context of an [*@minecraft/server-editor.ExtensionContext*](../../../scriptapi/minecraft/server-editor/ExtensionContext.md)

When the script manager initializes during level loading, the scripts are loaded from the behavior packs and executed.  As part of the global execution context, the scripts are free to register any number of extensions.

An Editor Extension is defined a name, an activation function and a shutdown function.



It is not recommended to directly use this function as the contract is not guaranteed to be stable, instead prefer [*@minecraft/server-editor.registerEditorExtension*](../../../scriptapi/minecraft/server-editor/minecraft-server-editor.md#registereditorextension) as it provides additional functionality and a stable contract.

## Properties

### **defaultToolGroupId**
`read-only defaultToolGroupId: string;`

Default identifier for tool rail grouping. All modal tools created from the extension will use this.

Type: *string*

### **description**
`read-only description: string;`

Description specified during registration for the extension.

Type: *string*

### **name**
`read-only name: string;`

Name of the extension.

Type: *string*

### **notes**
`read-only notes: string;`

Notes specified during registration for the extension.

Type: *string*
