---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/CustomCommand.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# CustomCommand Interface

Define the custom command, including name, permissions, and parameters.

## Properties

### **cheatsRequired**
`cheatsRequired?: boolean;`

Cheats must be enabled to run this command. Defaults to true.

Type: *boolean*

### **description**
`description: string;`

Command description as seen on the command line.

Type: *string*

### **mandatoryParameters**
`mandatoryParameters?: CustomCommandParameter[];`

List of mandatory command parameters.

Type: [*CustomCommandParameter*](CustomCommandParameter.md)[]

### **name**
`name: string;`

The name of the command. A namespace is required.

Type: *string*

### **optionalParameters**
`optionalParameters?: CustomCommandParameter[];`

List of optional command parameters.

Type: [*CustomCommandParameter*](CustomCommandParameter.md)[]

### **permissionLevel**
`permissionLevel: CommandPermissionLevel;`

The permission level required to execute the command.

Type: [*CommandPermissionLevel*](CommandPermissionLevel.md)
