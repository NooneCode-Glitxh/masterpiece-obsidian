---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/SpawnRulesReference/Examples/SpawnRulesComponents/spawn_delayfilter.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# Spawn Rules Documentation - minecraft:spawn_delayfilter

Delays entity spawning by a configurable amount of time after spawn conditions are met. Useful for preventing immediate respawning after mob deaths or creating spawn cooldowns for rare creatures.


## Delay Filter Properties

|Name       |Default Value |Type |Description |
|:----------|:-------------|:----|:-----------|
| identifier |  | String |  | 
| max | 0 | Integer number |  | 
| min | 0 | Integer number |  | 
| spawn_chance | 100 | Integer number |  | 