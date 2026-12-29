---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/PriorScriptAPI/minecraft/server-1xx/EntityQueryScoreOptions.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# EntityQueryScoreOptions Interface (Version 1.x.x)

> [!IMPORTANT]
> This documentation is for an older version of this module. Go to the latest documentation [*here*](../../../scriptapi/minecraft/server/EntityQueryScoreOptions.md).

Contains additional options for filtering players based on their score for an objective.

## Properties

### **exclude**
`exclude?: boolean;`

If set to true, entities and players within this score range are excluded from query results.

Type: *boolean*

### **maxScore**
`maxScore?: number;`

If defined, only players that have a score equal to or under maxScore are included.

Type: *number*

### **minScore**
`minScore?: number;`

If defined, only players that have a score equal to or over minScore are included.

Type: *number*

### **objective**
`objective?: string;`

Identifier of the scoreboard objective to filter on.

Type: *string*
