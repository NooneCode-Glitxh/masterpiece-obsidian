---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/BlockReference/Examples/BlockComponents/minecraftBlock_queued_ticking.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# Block Components Documentation - minecraft:queued_ticking

> [!IMPORTANT]
> This type is now deprecated, and no longer in use in the latest versions of Minecraft.

Triggers the specified event, either once, or at a regular interval equal to a number of ticks randomly chosen from the interval_range provided.


## Queued Ticking Properties

|Name       |Default Value |Type |Description |
|:----------|:-------------|:----|:-----------|
| interval_range | *not set* | Array of strings | A range of values, specified in ticks, that will be used to decide the interval between times this event triggers. | 
| looping | true | Boolean true/false | Does the event loop? | 
| on_tick | *not set* | Minecraft Event Trigger | The event that will be triggered once or on an interval. | 

### interval_range

A range of values, specified in ticks, that will be used to decide the interval between times this event triggers. Each interval will be chosen randomly from the range, so the times between this event triggering will differ given an interval_range of two different values. If the values in the interval_range are the same, the event will always be triggered after that number of ticks.

### looping

Does the event loop? If false, the event will only be triggered once, after a delay equal to a number of ticks randomly chosen from the interval_range. If true, the event will loop, and each interval between events will be equal to a number of ticks randomly chosen from the interval_range.
