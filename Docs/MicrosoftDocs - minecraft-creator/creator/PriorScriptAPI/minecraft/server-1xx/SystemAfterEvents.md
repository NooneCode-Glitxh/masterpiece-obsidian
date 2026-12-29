---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/PriorScriptAPI/minecraft/server-1xx/SystemAfterEvents.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# SystemAfterEvents Class (Version 1.x.x)

> [!IMPORTANT]
> This documentation is for an older version of this module. Go to the latest documentation [*here*](../../../scriptapi/minecraft/server/SystemAfterEvents.md).

Provides a set of events that fire within the broader scripting system within Minecraft.

## Properties

### **scriptEventReceive**
`read-only scriptEventReceive: ScriptEventCommandMessageAfterEventSignal;`

An event that fires when a /scriptevent command is set. This provides a way for commands and other systems to trigger behavior within script.

Type: [*ScriptEventCommandMessageAfterEventSignal*](ScriptEventCommandMessageAfterEventSignal.md)

Notes:
  - This property can be read in early-execution mode.
