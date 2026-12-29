---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/EntityReference/Examples/EntityGoals/minecraftBehavior_move_indoors.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# Entity Documentation - minecraft:behavior.move_indoors

Allows this entity to move indoors.


## Entity Move Indoors Behavior Properties

|Name       |Default Value |Type |Description |
|:----------|:-------------|:----|:-----------|
| control_flags | [] | [Control Flags](#control-flags-choices) choices |  | 
| priority | 0 | Integer number | As priority approaches 0, the priority is increased. The higher the priority, the sooner this behavior will be executed as a goal. | 
| speed_multiplier | 0.800000011920929 | Decimal number | The movement speed modifier to apply to the entity while it is moving indoors. | 
| timeout_cooldown | 8 | Decimal number | The cooldown time in seconds before the goal can be reused after pathfinding fails | 

### Control Flags choices

|Value       |Title |Description |
|:-----------|:-----|:-----------|
| jump | Jump | |
| look | Look | |
| move | Move | |

## Samples
