---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/MCToolsValReference/vscodefile.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# VS Code Files Validation Rules
Validates VS Code configuration files (tasks.json, launch.json) in projects. Checks for proper Minecraft-related task and debug configurations.
## Rules Summary
| Rule ID | Rule | Severity | Auto-Fix |
|:--------|:-----|:---------|:---------|
| [VSCODEFILE100](#vscodefile100) | No Deploy Tasks | 🔵 Recommendation |  |
| [VSCODEFILE101](#vscodefile101) | No Debug Config | 🔵 Recommendation |  |

---
## Rule Details

### VSCODEFILE100
**🔵 No Deploy Tasks**  
**Severity**: Recommendation

#### What This Checks
The project contains a .vscode/tasks.json file but does not have any Minecraft deployment tasks configured. Consider adding tasks for deploying to Minecraft.

### VSCODEFILE101
**🔵 No Debug Config**  
**Severity**: Recommendation

#### What This Checks
The project contains a .vscode/launch.json file but is not configured for launching a Minecraft Dedicated Server debug session. Consider adding a debug configuration.
