---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/ParticlesReference/Examples/ParticleComponents/emitter_rate_instant.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# Particles Documentation - minecraft:emitter_rate_instant

Spawns all particles in a single instant burst when the emitter activates. Unlike steady emission that spawns particles over time, this creates an immediate cloud of particles—perfect for explosions, block destruction debris, potion splash impacts, ender teleportation effects, and any effect that needs an instantaneous particle release.


## Client Particles Emitter Rate Instant Properties

|Name       |Default Value |Type |Description |
|:----------|:-------------|:----|:-----------|
| num_particles | *not set* | Molang | The number of particles to emit. Can be a number or Molang expression. | 
| num_particles (as Named set of objects) | *not set* | Key/item pairs of [Num Particles (Legacy Molang Expression)](#legacy-molang-expression) items |  | 
| num_particles (as Decimal number) | *not set* | Decimal number |  | 

### Legacy Molang Expression

#### Legacy Molang Expression Properties

**JSON path:** `num_particles`

|Name       |Default Value |Type |Description |
|:----------|:-------------|:----|:-----------|
| expression | *not set* | String |  | 
| version | *not set* | Integer number |  | 