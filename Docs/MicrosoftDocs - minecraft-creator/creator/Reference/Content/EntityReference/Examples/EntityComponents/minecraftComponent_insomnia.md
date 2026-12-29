---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/EntityReference/Examples/EntityComponents/minecraftComponent_insomnia.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# Entity Documentation - minecraft:insomnia

Adds a timer since last rested to see if phantoms should spawn.


## Entity Insomnia Properties

|Name       |Default Value |Type |Description |Example Values |
|:----------|:-------------|:----|:-----------|:------------- |
| days_until_insomnia | 3 | Decimal number | Number of days the mob has to stay up until the insomnia effect begins. | Player: `3` | 

## Samples

#### [Player](https://github.com/Mojang/bedrock-samples/tree/preview/behavior_pack/entities/player.json)


```json
"minecraft:insomnia": {
  "days_until_insomnia": 3
}
```
