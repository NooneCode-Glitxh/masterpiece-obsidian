---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/debug-utilities/DiagnosticsView.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# DiagnosticsView Class

Represents a registered diagnostics view that can receive stat data to display in the live diagnostics panel in the debugger.

## Methods
- [pushStats](#pushstats)

### **pushStats**
`
pushStats(stats: DiagnosticsStat[]): void
`

Pushes a new set of stats to this diagnostics view to be displayed. For tables, each stat name is a row key: pushing the same name again replaces that row's values without removing other rows. Chart values are samples over time. Stats are scoped to this view and can be pushed at most once per tick.

#### **Parameters**
- **stats**: [*DiagnosticsStat*](DiagnosticsStat.md)[]
  
  An array of DiagnosticsStat objects containing the stat names and values to display.
  
Notes:
- This function can throw errors.
  - Throws [*DiagnosticsError*](DiagnosticsError.md)
