---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/ParticlesReference/Examples/ParticleComponents/particle_effect_description.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# Particles Documentation - minecraft:particle_effect_description

The description MUST contain an identifier and basic_render_parameters.


## Client Particles Particle Effect Description Properties

|Name       |Default Value |Type |Description |
|:----------|:-------------|:----|:-----------|
| basic_render_parameters | *not set* | [Basic Render Parameters](#client-particles-particle-effect-basic-render-parameters) item | The parameters MUST contain a material and texture. | 
| identifier | *not set* | String |  | 

### Client Particles Particle Effect Basic Render Parameters
The parameters MUST contain a material and texture.


#### Client Particles Particle Effect Basic Render Parameters Properties

**JSON path:** `basic_render_parameters`

|Name       |Default Value |Type |Description |
|:----------|:-------------|:----|:-----------|
| material | *not set* | String | The material used for rendering the particle effect. | 
| texture | *not set* | String | The texture path used for the particle effect. | 