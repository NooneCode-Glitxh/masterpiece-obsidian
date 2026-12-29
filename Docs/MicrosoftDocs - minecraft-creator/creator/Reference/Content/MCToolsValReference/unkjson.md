---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/MCToolsValReference/unkjson.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# Unknown JSON Validation Rules
Identifies JSON files that don't match any known Minecraft content schema. Unknown JSON files may indicate misplaced content or unsupported custom formats.
## Rules Summary
| Rule ID | Rule | Severity | Auto-Fix |
|:--------|:-----|:---------|:---------|
| [UNKJSON101](#unkjson101) | Unknown JSON Type | 🟡 Warning |  |

---
## Rule Details

### UNKJSON101
**🟡 Unknown JSON Type**  
**Severity**: Warning

#### What This Checks
Warning when a JSON file is found that doesn't match any recognized Minecraft schema. The file may be in the wrong location, use an outdated format, or be non-Minecraft content.

#### Technical Details
Data contains the path to the unrecognized JSON file.
