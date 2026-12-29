---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/ParticlesReference/Examples/ParticleComponents/particle_visual_effect_event.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# Particles Documentation - minecraft:particle_visual_effect_event

Spawns another particle effect when triggered by particle events, enabling cascading visual sequences. Reference other particle effects by identifier to create chains like explosions spawning embers, impacts creating dust clouds, or magical projectiles trailing sparkles. Builds complex layered effects from simpler reusable components.


## Client Particles Particle Visual Effect Event Properties

|Name       |Default Value |Type |Description |
|:----------|:-------------|:----|:-----------|
| effect | *not set* | String |  | 
| pre_effect_expression | 0 | Keyed set of strings |  | 
| pre_effect_expression (as Named set of objects) | *not set* | Key/item pairs of [Pre Effect Expression (Legacy Molang Expression)](#legacy-molang-expression) items |  | 
| pre_effect_expression (as Decimal number) | *not set* | Decimal number |  | 
| type | *not set* | [Type](#type-choices) choices |  | 

### Legacy Molang Expression

#### Legacy Molang Expression Properties

**JSON path:** `pre_effect_expression`

|Name       |Default Value |Type |Description |
|:----------|:-------------|:----|:-----------|
| expression | *not set* | String |  | 
| version | *not set* | Integer number |  | 

### Type choices

|Value       |Title |Description |
|:-----------|:-----|:-----------|
| emitter | Emitter | |
| emitter_bound | Emitter bound | |
| particle | Particle | |
| particle_with_velocity | Particle with velocity | |