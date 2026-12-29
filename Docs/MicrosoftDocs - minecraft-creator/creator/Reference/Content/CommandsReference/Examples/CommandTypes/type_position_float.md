---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/CommandsReference/Examples/CommandTypes/type_position_float.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# Position (x y z)

A 3D position in the world. Can use absolute coordinates, relative coordinates (~), or local coordinates (^).

**Format:** `x y z, ~ ~ ~, or ^ ^ ^`

## Examples

### Relative

| Example | Description |
|:--------|:------------|
| `~ ~ ~` | Current position (where command executes) |
| `~ ~1 ~` | One block above current position |
| `~ ~-1 ~` | One block below current position |
| `~5 ~ ~` | 5 blocks east (positive X) |
| `~0 ~0 ~0` | Explicit relative (same as ~ ~ ~) |

### Local

| Example | Description |
|:--------|:------------|
| `^ ^ ^1` | One block in front (facing direction) |
| `^ ^ ^-1` | One block behind |
| `^1 ^ ^` | One block to the left |

### Absolute

| Example | Description |
|:--------|:------------|
| `0 64 0` | World origin at sea level |
