---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/PriorScriptAPI/minecraft/server-1xx/CommandResult.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# CommandResult Class (Version 1.x.x)

> [!IMPORTANT]
> This documentation is for an older version of this module. Go to the latest documentation [*here*](../../../scriptapi/minecraft/server/CommandResult.md).

Contains return data on the result of a command execution.

## Properties

### **successCount**
`read-only successCount: number;`

If the command operates against a number of entities, blocks, or items, this returns the number of successful applications of this command.

Type: *number*
