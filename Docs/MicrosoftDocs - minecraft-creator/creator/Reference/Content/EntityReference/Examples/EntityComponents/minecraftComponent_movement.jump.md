---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/EntityReference/Examples/EntityComponents/minecraftComponent_movement.jump.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# Entity Documentation - minecraft:movement.jump

Move control that causes the mob to jump as it moves with a specified delay between jumps.

> [!Note]
> In order to follow targets, this entity must have the `minecraft:behavior.slime_attack` component, otherwise the entity will jump in the direction it's looking in.


## Entity Jump Movement Properties

|Name       |Default Value |Type |Description |
|:----------|:-------------|:----|:-----------|
| jump_delay | {"max":0,"min":0} | [Jump Delay](#legacy-floatrange) item | Delay in seconds after landing when using the slime move control. Can be a single number, an array [min, max], or an object with range_min and range_max. | 
| max_turn | 30 | Decimal number | The maximum number in degrees the mob can turn per tick. | 

### Legacy FloatRange

#### Legacy FloatRange Properties

**JSON path:** `jump_delay`

|Name       |Default Value |Type |Description |
|:----------|:-------------|:----|:-----------|
| max | 0 | Decimal number |  | 
| min | 0 | Decimal number |  | 

## Samples
