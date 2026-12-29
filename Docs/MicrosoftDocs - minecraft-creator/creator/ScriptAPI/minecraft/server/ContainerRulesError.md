---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/ContainerRulesError.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# ContainerRulesError Class

## Extends
- *Error*

Error thrown if [*@minecraft/server.ContainerRules*](../../../scriptapi/minecraft/server/ContainerRules.md) are broken on container operations.

## Properties

### **reason**
`read-only reason: ContainerRulesErrorReason;`

The specific reason the error was thrown.

Type: [*ContainerRulesErrorReason*](ContainerRulesErrorReason.md)

Notes:
  - This property can be read in early-execution mode.
