---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/SpawnRulesReference/Examples/SpawnRulesComponents/spawn_difficultyfilter.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# Spawn Rules Documentation - minecraft:spawn_difficultyfilter

Restricts mob spawning to specific difficulty levels (Peaceful, Easy, Normal, Hard). For example, hostile mobs don't spawn on Peaceful, and some dangerous variants only appear on Hard difficulty.


## Difficulty Filter Properties

|Name       |Default Value |Type |Description |
|:----------|:-------------|:----|:-----------|
| max | hard | [Max](#max-choices) choices |  | 
| min | peaceful | [Min](#max-choices) choices |  | 

### Max choices

|Value       |Title |Description |
|:-----------|:-----|:-----------|
| easy | Easy | |
| hard | Hard | |
| normal | Normal | |
| peaceful | Peaceful | |