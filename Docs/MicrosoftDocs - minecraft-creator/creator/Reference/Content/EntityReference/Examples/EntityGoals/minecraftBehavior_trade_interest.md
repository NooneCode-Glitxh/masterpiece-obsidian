---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/EntityReference/Examples/EntityGoals/minecraftBehavior_trade_interest.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# Entity Documentation - minecraft:behavior.trade_interest

Allows the mob to look at a player that is holding a tradable item.


## Entity Trade Interest Behavior Properties

|Name       |Default Value |Type |Description |
|:----------|:-------------|:----|:-----------|
| carried_item_switch_time | 2 | Decimal number | The max time in seconds that the trader will hold an item before attempting to switch for a different item that takes the same trade | 
| control_flags | [] | [Control Flags](#control-flags-choices) choices |  | 
| cooldown | 2 | Decimal number | The time in seconds before the trader can use this goal again | 
| interest_time | 45 | Decimal number | The max time in seconds that the trader will be interested with showing its trade items | 
| priority | 0 | Integer number | As priority approaches 0, the priority is increased. The higher the priority, the sooner this behavior will be executed as a goal. | 
| remove_item_time | 1 | Decimal number | The max time in seconds that the trader will wait when you no longer have items to trade | 
| within_radius | 0 | Decimal number | Distance in blocks this mob can be interested by a player holding an item they like | 

### Control Flags choices

|Value       |Title |Description |
|:-----------|:-----|:-----------|
| jump | Jump | |
| look | Look | |
| move | Move | |

## Samples
