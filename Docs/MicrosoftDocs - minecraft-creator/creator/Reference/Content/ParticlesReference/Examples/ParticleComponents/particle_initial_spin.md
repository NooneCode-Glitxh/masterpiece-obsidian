---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/ParticlesReference/Examples/ParticleComponents/particle_initial_spin.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# Particles Documentation - minecraft:particle_initial_spin

Sets the starting rotation angle and spin velocity for each particle. Initial rotation provides random orientation variety, while spin_rate creates continuous rotation during the particle's lifetime. Use for debris that tumbles, leaves spinning as they fall, sparks that twist, or any particle needing rotational motion.


## Client Particles Particle Initial Spin Properties

|Name       |Default Value |Type |Description |
|:----------|:-------------|:----|:-----------|
| rotation | 0 | Keyed set of strings |  | 
| rotation (as Named set of objects) | *not set* | Key/item pairs of [Rotation (Legacy Molang Expression)](#legacy-molang-expression) items |  | 
| rotation (as Decimal number) | *not set* | Decimal number |  | 
| rotation_rate | 0 | Keyed set of strings |  | 
| rotation_rate (as Named set of objects) | *not set* | Key/item pairs of [Rotation Rate (Legacy Molang Expression)](#legacy-molang-expression) items |  | 
| rotation_rate (as Decimal number) | *not set* | Decimal number |  | 

### Legacy Molang Expression

#### Legacy Molang Expression Properties

**JSON path:** `rotation`

|Name       |Default Value |Type |Description |
|:----------|:-------------|:----|:-----------|
| expression | *not set* | String |  | 
| version | *not set* | Integer number |  | 