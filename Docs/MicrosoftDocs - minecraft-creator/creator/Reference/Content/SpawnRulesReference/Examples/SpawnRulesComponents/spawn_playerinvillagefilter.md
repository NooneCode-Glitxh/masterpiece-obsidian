---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/SpawnRulesReference/Examples/SpawnRulesComponents/spawn_playerinvillagefilter.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# Spawn Rules Documentation - minecraft:spawn_playerinvillagefilter

Restricts spawning based on whether a player is within village boundaries. Used for village-specific spawns like iron golems, cats, and raid mobs that should only appear when players are near villages.


## Player In Village Filter Properties

|Name       |Default Value |Type |Description |
|:----------|:-------------|:----|:-----------|
| distance | *not set* | Integer number |  | 
| village_border_tolerance | 10 | Integer number |  | 