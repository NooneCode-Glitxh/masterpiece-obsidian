---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/BlockReference/Examples/BlockComponents/minecraftBlock_random_ticking.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# Block Components Documentation - minecraft:random_ticking

> [!IMPORTANT]
> This type is now deprecated, and no longer in use in the latest versions of Minecraft.

Triggers the specified event randomly based on the random tick speed gamerule. The random tick speed determines how often blocks are updated. Some other examples of game mechanics that use random ticking are crop growth and fire spreading.


## Random Ticking Properties

|Name       |Default Value |Type |Description |
|:----------|:-------------|:----|:-----------|
| on_tick | *not set* | Minecraft Event Trigger | The event that will be triggered on random ticks. | 