---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/ParticlesReference/Examples/ParticleComponents/particle_initialization.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# Particles Documentation - minecraft:particle_initialization

Runs Molang expressions when each individual particle spawns to initialize per-particle variables. Unlike emitter_initialization which runs once per emitter, this executes for every particle—enabling randomized properties, unique trajectories, or per-particle state that persists through the particle's lifetime.


## Client Particles Particle Initialization Properties

|Name       |Default Value |Type |Description |
|:----------|:-------------|:----|:-----------|
| per_render_expression | 0 | Keyed set of strings |  | 
| per_render_expression (as Named set of objects) | *not set* | Key/item pairs of [Per Render Expression (Legacy Molang Expression)](#legacy-molang-expression) items |  | 
| per_render_expression (as Decimal number) | *not set* | Decimal number |  | 
| per_update_expression | 0 | Keyed set of strings |  | 
| per_update_expression (as Named set of objects) | *not set* | Key/item pairs of [Per Update Expression (Legacy Molang Expression)](#legacy-molang-expression) items |  | 
| per_update_expression (as Decimal number) | *not set* | Decimal number |  | 

### Legacy Molang Expression

#### Legacy Molang Expression Properties

**JSON path:** `per_render_expression`

|Name       |Default Value |Type |Description |
|:----------|:-------------|:----|:-----------|
| expression | *not set* | String |  | 
| version | *not set* | Integer number |  | 