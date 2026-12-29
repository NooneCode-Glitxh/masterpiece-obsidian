---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/MCToolsValReference/geofmt.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# Geometry Format Validation Rules
Validates model geometry files for format compatibility and restricted features. Identifies geometry features that may not work on all platforms.
## Rules Summary
| Rule ID | Rule | Severity | Auto-Fix |
|:--------|:-----|:---------|:---------|
| [GEOFMT101](#geofmt101) | Restricted Poly Mesh | 🔴 Error |  |
| [GEOFMT102](#geofmt102) | JSON Syntax Error (Geometry) | 🔴 Error |  |

---
## Rule Details

### GEOFMT101
**🔴 Restricted Poly Mesh**  
**Severity**: Error

#### What This Checks
Error when geometry contains poly_mesh data. Poly meshes are a restricted feature that may not be available on all platforms.

#### Technical Details
Data contains the geometry identifier with poly_mesh.

### GEOFMT102
**🔴 JSON Syntax Error (Geometry)**  
**Severity**: Error

#### What This Checks
Error when the geometry JSON file could not be parsed. Check for syntax errors in the geometry definition.

#### Technical Details
Data contains the JSON parse error message.
