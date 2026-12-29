---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/MCToolsValReference/summary.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# Project Summary Validation Rules
Provides high-level summary information about the project's manifests and pack configuration.
## Rules Summary
| Rule ID | Rule | Severity | Auto-Fix |
|:--------|:-----|:---------|:---------|
| [SUMMARY101](#summary101) | Resource Manifest | ℹ️ Info |  |
| [SUMMARY102](#summary102) | Behavior Manifest | ℹ️ Info |  |

---
## Rule Details

### SUMMARY101
**ℹ️ Resource Manifest**  
**Severity**: Info

#### What This Checks
Summary of the resource pack manifest.json including name, description, UUID, and version information.

#### Technical Details
Data contains formatted manifest details including name, description, UUID, and version.

### SUMMARY102
**ℹ️ Behavior Manifest**  
**Severity**: Info

#### What This Checks
Summary of the behavior pack manifest.json including name, description, UUID, version, and script module dependencies.

#### Technical Details
Data contains formatted manifest details including name, description, UUID, version, and dependencies.
