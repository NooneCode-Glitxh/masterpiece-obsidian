---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/MCToolsValReference/textureref.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# Texture References Validation Rules
Collects and aggregates all texture references from across the project including entity textures, block textures, particle effects, and UI elements.
## Rules Summary
| Rule ID | Rule | Severity | Auto-Fix |
|:--------|:-----|:---------|:---------|
| [TEXTUREREF101](#textureref101) | Reference List | ℹ️ Info |  |

---
## Rule Details

### TEXTUREREF101
**ℹ️ Reference List**  
**Severity**: Info

#### What This Checks
Aggregated list of all texture file references found in the project. Used to verify that referenced textures exist and are properly formatted.

#### Technical Details
Data contains the texture path being referenced.
