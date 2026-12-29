---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/CommandsReference/Examples/CommandTypes/type_gamerule.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# Game Rule

A world setting that can be changed.

**Format:** `gamerule_name`

## Examples

### Boolean Rules

| Example | Description |
|:--------|:------------|
| `doDaylightCycle` | Whether time passes |
| `doWeatherCycle` | Whether weather changes |
| `doMobSpawning` | Whether mobs spawn naturally |
| `keepInventory` | Keep items on death |
| `mobGriefing` | Whether mobs can change blocks |
| `doFireTick` | Whether fire spreads |
| `commandBlockOutput` | Show command block output |
| `showCoordinates` | Show coordinates on screen |

### Integer Rules

| Example | Description |
|:--------|:------------|
| `randomTickSpeed` | Speed of random block updates (default 1) |
| `spawnRadius` | Radius around spawn for respawning |
