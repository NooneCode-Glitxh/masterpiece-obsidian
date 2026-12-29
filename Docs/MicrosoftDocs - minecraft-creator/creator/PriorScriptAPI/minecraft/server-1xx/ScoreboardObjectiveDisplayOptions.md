---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/PriorScriptAPI/minecraft/server-1xx/ScoreboardObjectiveDisplayOptions.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# ScoreboardObjectiveDisplayOptions Interface (Version 1.x.x)

> [!IMPORTANT]
> This documentation is for an older version of this module. Go to the latest documentation [*here*](../../../scriptapi/minecraft/server/ScoreboardObjectiveDisplayOptions.md).

Contains additional options for how a scoreboard should be displayed within its display slot.

## Properties

### **objective**
`objective: ScoreboardObjective;`

Objective to be displayed.

Type: [*ScoreboardObjective*](ScoreboardObjective.md)

### **sortOrder**
`sortOrder?: ObjectiveSortOrder;`

The sort order to display the objective items within.

Type: [*ObjectiveSortOrder*](ObjectiveSortOrder.md)
