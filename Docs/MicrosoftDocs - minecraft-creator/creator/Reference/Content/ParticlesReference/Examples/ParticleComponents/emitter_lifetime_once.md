---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/ParticlesReference/Examples/ParticleComponents/emitter_lifetime_once.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# Particles Documentation - minecraft:emitter_lifetime_once

Creates a single-burst particle effect that runs once and stops. The emitter activates for the specified active_time duration, emits particles, then terminates. Ideal for impact effects like explosions, block breaking, critical hits, potion splashes, and other momentary visual feedback.


## Client Particles Emitter Lifetime Once Properties

|Name       |Default Value |Type |Description |
|:----------|:-------------|:----|:-----------|
| active_time | 0 | Molang | The time in seconds that the emitter is active. Can be a number or Molang expression. | 
| active_time (as Named set of objects) | *not set* | Key/item pairs of [Active Time (Legacy Molang Expression)](#legacy-molang-expression) items |  | 
| active_time (as Decimal number) | *not set* | Decimal number |  | 

### Legacy Molang Expression

#### Legacy Molang Expression Properties

**JSON path:** `active_time`

|Name       |Default Value |Type |Description |
|:----------|:-------------|:----|:-----------|
| expression | *not set* | String |  | 
| version | *not set* | Integer number |  | 