---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/EntityReference/Examples/EventActions/play_sound.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# Entity Actions Documentation - minecraft:play_sound

Plays a sound as part of an entity event response.

> [!Note]
> This item requires a format version of at least 1.21.50.


## Play Sound Properties

|Name       |Default Value |Type |Description |
|:----------|:-------------|:----|:-----------|
| sound | *not set* | String | The identifier of the sound to play. | 

## Samples


```json
{
	"play_sound": {
		"sound": "death"
	}
}
```
