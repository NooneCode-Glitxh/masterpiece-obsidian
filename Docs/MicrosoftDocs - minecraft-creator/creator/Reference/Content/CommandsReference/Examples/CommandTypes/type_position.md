---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/CommandsReference/Examples/CommandTypes/type_position.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# Block Position

A 3D block position (integer coordinates).

**Format:** `x y z or ~ ~ ~`

**Alias of:** type_position_float

## Examples

### Values

| Example | Description |
|:--------|:------------|
| `100 64 -200` | Absolute coordinates |
| `~10 ~ ~` | Relative to executor (10 blocks east) |
| `~ ~5 ~` | Relative (5 blocks up) |
| `~ ~ ~` | Current position |
