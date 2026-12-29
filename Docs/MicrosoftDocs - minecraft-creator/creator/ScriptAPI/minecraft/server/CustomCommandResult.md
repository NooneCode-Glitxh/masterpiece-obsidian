---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/CustomCommandResult.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# CustomCommandResult Interface

Interface returned from custom command callback function.

## Properties

### **message**
`message?: RawMessage | string;`

Message displayed to chat after command execution. Accepts a [*@minecraft/server.RawMessage*](../../../scriptapi/minecraft/server/RawMessage.md) or a plain string.

Type: [*RawMessage*](RawMessage.md) | *string*

### **status**
`status: CustomCommandStatus;`

Command execution Success or Failure. Determines how the status message is displayed.

Type: [*CustomCommandStatus*](CustomCommandStatus.md)
