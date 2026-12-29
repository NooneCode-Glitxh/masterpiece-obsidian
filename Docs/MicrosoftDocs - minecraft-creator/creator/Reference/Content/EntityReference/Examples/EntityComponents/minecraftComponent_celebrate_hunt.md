---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/EntityReference/Examples/EntityComponents/minecraftComponent_celebrate_hunt.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# Entity Documentation - minecraft:celebrate_hunt

Specifies hunt celebration behaviour.


## Celebrate Hunt Properties

|Name       |Default Value |Type |Description |
|:----------|:-------------|:----|:-----------|
| broadcast | true | Boolean true/false | If true, celebration will be broadcasted to other entities in the radius. | 
| celeberation_targets | *not set* | Minecraft filter | The list of conditions that target of hunt must satisfy to initiate celebration. | 
| celebrate_sound | *not set* | String | The sound event to play when the mob is celebrating | 
| duration | 4 | Integer number | Duration, in seconds, of celebration | 
| radius | 16 | Decimal number | If broadcast is enabled, specifies the radius in which it will notify other entities for celebration. | 
| sound_interval | 0 | Range of integers | The range of time in seconds to randomly wait before playing the sound again | 

## Samples
