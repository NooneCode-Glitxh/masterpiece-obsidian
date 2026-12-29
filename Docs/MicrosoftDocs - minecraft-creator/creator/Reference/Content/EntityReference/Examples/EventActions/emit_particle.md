---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/EntityReference/Examples/EventActions/emit_particle.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# Entity Actions Documentation - minecraft:emit_particle

Emits a particle specified via the particle attribute.

> [!Note]
> This item requires a format version of at least 1.21.50.


## Emit Particle Properties

|Name       |Default Value |Type |Description |
|:----------|:-------------|:----|:-----------|
| particle | *not set* | String | Identifier of the particle to emit. | 

## Samples


```json
{
	"emit_particle": {
		"particle": "creakingcrumble"
	}
}
```
