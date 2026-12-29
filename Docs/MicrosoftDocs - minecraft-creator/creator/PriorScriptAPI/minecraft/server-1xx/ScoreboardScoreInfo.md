---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/PriorScriptAPI/minecraft/server-1xx/ScoreboardScoreInfo.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# ScoreboardScoreInfo Class (Version 1.x.x)

> [!IMPORTANT]
> This documentation is for an older version of this module. Go to the latest documentation [*here*](../../../scriptapi/minecraft/server/ScoreboardScoreInfo.md).

Contains a pair of a scoreboard participant and its respective score.

## Properties

### **participant**
`read-only participant: ScoreboardIdentity;`

This scoreboard participant for this score.

Type: [*ScoreboardIdentity*](ScoreboardIdentity.md)

### **score**
`read-only score: number;`

Score value of the identity for this objective.

Type: *number*
