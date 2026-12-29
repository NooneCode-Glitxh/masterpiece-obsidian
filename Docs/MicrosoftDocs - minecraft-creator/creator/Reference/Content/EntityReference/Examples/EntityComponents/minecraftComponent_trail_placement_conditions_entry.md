---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/EntityReference/Examples/EntityComponents/minecraftComponent_trail_placement_conditions_entry.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# Entity Documentation - minecraft:trail_placement_conditions_entry


## Entity Trail Placement Conditions Entry Properties

|Name       |Default Value |Type |Description |
|:----------|:-------------|:----|:-----------|
| block_types (Block Types) | [] | Array of [Block Types](#block-types) items | Block types that satisfy this condition at its vertical offset from the placement position. Value must have at least 1 items. | 
| block_types (as String) | *not set* | String |  | 
| block_types (as Object) | *not set* | Object |  | 
| y_offset | 0 | Integer number | Vertical offset from the trail block placement position. Defaults to 0. Value must be >= -16. Value must be <= 16. | 

### Block Types

#### Block Types Properties

**JSON path:** `block_types`

|Name       |Default Value |Type |Description |
|:----------|:-------------|:----|:-----------|
| name |  | String |  | 
| states | {} | Integer number |  | 
| states (as String) | *not set* | String |  | 
| states (as Boolean true/false) | *not set* | Boolean true/false |  | 
| tags |  | String |  | 