---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/ParticlesReference/Examples/ParticleComponents/particle_curve_chain_entry.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# Particles Documentation - minecraft:particle_curve_chain_entry


## Client Particles Particle Curve Chain Entry Properties

|Name       |Default Value |Type |Description |
|:----------|:-------------|:----|:-----------|
| node | *not set* | [Node](#client-particles-particle-curve-bezier-chain-node) item | Requires `value` or both `left_value`/`right_value`, and `slope` or both `left_slope`/`right_slope`; combined fields take precedence. | 
| time | *not set* | String |  | 

### node

Requires `value` or both `left_value`/`right_value`, and `slope` or both `left_slope`/`right_slope`; combined fields take precedence.  Requires `value` or both `left_value`/`right_value`, and `slope` or both `left_slope`/`right_slope`.


### Client Particles Particle Curve Bezier Chain Node
Requires `value` or both `left_value`/`right_value`, and `slope` or both `left_slope`/`right_slope`; combined fields take precedence.


#### Client Particles Particle Curve Bezier Chain Node Properties

**JSON path:** `node`

|Name       |Default Value |Type |Description |
|:----------|:-------------|:----|:-----------|
| left_slope | *not set* | Decimal number |  | 
| left_value | *not set* | Decimal number |  | 
| right_slope | *not set* | Decimal number |  | 
| right_value | *not set* | Decimal number |  | 
| slope | *not set* | Decimal number |  | 
| value | *not set* | Decimal number |  | 