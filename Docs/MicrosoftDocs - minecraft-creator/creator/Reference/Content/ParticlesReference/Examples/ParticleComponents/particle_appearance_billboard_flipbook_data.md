---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/ParticlesReference/Examples/ParticleComponents/particle_appearance_billboard_flipbook_data.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# Particles Documentation - minecraft:particle_appearance_billboard_flipbook_data

Enables sprite sheet animation for particle billboards, cycling through frames over the particle's lifetime. Configure the texture grid dimensions, animation speed, and whether to loop or stretch timing. Essential for animated particles like animated flames, water splashes with frames, explosion sequences, and any particle using multi-frame textures.


## Client Particles Particle Appearance Billboard Flipbook Data Properties

|Name       |Default Value |Type |Description |
|:----------|:-------------|:----|:-----------|
| base_UV | *not set* | Keyed set of strings |  | 
| base_UV (as Named set of objects) | *not set* | Key/item pairs of [Base UV (Legacy Molang Expression)](#legacy-molang-expression) items |  | 
| base_UV (as Decimal number) | *not set* | Decimal number |  | 
| frames_per_second | 0 | Decimal number |  | 
| loop | false | Boolean true/false |  | 
| max_frame | *not set* | Keyed set of strings |  | 
| max_frame (as Named set of objects) | *not set* | Key/item pairs of [Max Frame (Legacy Molang Expression)](#legacy-molang-expression) items |  | 
| max_frame (as Decimal number) | *not set* | Decimal number |  | 
| size_UV | [1, 1] | Array of numbers |  | 
| step_UV | [0, 0] | Array of numbers |  | 
| stretch_to_lifetime | false | Boolean true/false |  | 

### Legacy Molang Expression

#### Legacy Molang Expression Properties

**JSON path:** `base_UV`

|Name       |Default Value |Type |Description |
|:----------|:-------------|:----|:-----------|
| expression | *not set* | String |  | 
| version | *not set* | Integer number |  | 