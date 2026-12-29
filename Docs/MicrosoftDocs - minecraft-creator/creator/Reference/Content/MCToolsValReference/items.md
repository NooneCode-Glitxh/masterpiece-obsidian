---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/MCToolsValReference/items.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# Content Counts Validation Rules
Provides counts of various content types found in the project including packs, entities, blocks, items, and other definitions.
## Rules Summary
| Rule ID | Rule | Severity | Auto-Fix |
|:--------|:-----|:---------|:---------|
| [ITEMS102](#items102) | Behavior Pack | ℹ️ Info |  |
| [ITEMS103](#items103) | Resource Pack | ℹ️ Info |  |

---
## Rule Details

### ITEMS102
**ℹ️ Behavior Pack**  
**Severity**: Info

#### What This Checks
Indicates a behavior pack manifest.json was found in the project.

#### Technical Details
Data contains a count (1) indicating a behavior pack exists.

### ITEMS103
**ℹ️ Resource Pack**  
**Severity**: Info

#### What This Checks
Indicates a resource pack manifest.json was found in the project.

#### Technical Details
Data contains a count (1) indicating a resource pack exists.
