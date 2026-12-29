---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/PriorScriptAPI/minecraft/server-1xx/GameRuleChangeAfterEvent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# GameRuleChangeAfterEvent Class (Version 1.x.x)

> [!IMPORTANT]
> This documentation is for an older version of this module. Go to the latest documentation [*here*](../../../scriptapi/minecraft/server/GameRuleChangeAfterEvent.md).

Contains information regarding a changed world.gameRules property.

## Properties

### **rule**
`read-only rule: GameRule;`

The rule identifier pertaining to the changed world.gameRules property.

Type: [*GameRule*](GameRule.md)

### **value**
`read-only value: boolean | number;`

The value of the world.gameRules property after being changed.

Type: *boolean* | *number*
