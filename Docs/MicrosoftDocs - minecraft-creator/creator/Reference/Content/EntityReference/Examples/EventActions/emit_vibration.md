---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/EntityReference/Examples/EventActions/emit_vibration.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# Entity Actions Documentation - minecraft:emit_vibration

Allows the entity to emit a vibration having the entity itself as its source.


## Emit Vibration Properties

|Name       |Default Value |Type |Description |
|:----------|:-------------|:----|:-----------|
| vibration | *not set* | [Vibration](#vibration-choices) choices | Type of vibration to emit. | 

### Vibration choices

|Value       |Title |Description |
|:-----------|:-----|:-----------|
| entity_interact | Entity Interact | |
| entity_act | Entity Act | |
| entity_die | Entity Die | |

## Samples


```json
{
	"emit_vibration": {
		"vibration": "entity_act"
	}
}
```
