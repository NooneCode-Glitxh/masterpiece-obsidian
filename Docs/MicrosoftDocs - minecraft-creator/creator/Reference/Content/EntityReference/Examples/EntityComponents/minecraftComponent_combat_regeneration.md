---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/EntityReference/Examples/EntityComponents/minecraftComponent_combat_regeneration.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# Entity Documentation - minecraft:combat_regeneration

Gives `Regeneration I` and removes `Mining Fatigue` from the mob that kills the entity's attack target.


## Combat Regeneration Properties

|Name       |Default Value |Type |Description |
|:----------|:-------------|:----|:-----------|
| apply_to_family | false | Boolean true/false | Determines if the mob will grant mobs of the same type combat buffs if they kill the target. | 
| apply_to_self | false | Boolean true/false | Determines if the mob will grant itself the combat buffs if it kills the target. | 
| regeneration_duration | 5 | Integer number | The duration in seconds of Regeneration I added to the mob. Can also be set to "infinite" | 

## Samples
