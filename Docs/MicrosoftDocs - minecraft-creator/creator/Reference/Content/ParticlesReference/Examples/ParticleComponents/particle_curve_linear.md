---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/ParticlesReference/Examples/ParticleComponents/particle_curve_linear.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# Particles Documentation - minecraft:particle_curve_linear

Creates animation curves using linear interpolation between keyframe values. Define input range and corresponding output values; the curve linearly blends between adjacent keyframes. Simpler than bezier curves but effective for straightforward animations like size growing, alpha fading, or color shifting over particle lifetime.


## Client Particles Particle Curve Linear Properties

|Name       |Default Value |Type |Description |
|:----------|:-------------|:----|:-----------|
| horizontal_range | 1 | Keyed set of strings |  | 
| horizontal_range (as Named set of objects) | *not set* | Key/item pairs of [Horizontal Range (Legacy Molang Expression)](#legacy-molang-expression) items |  | 
| horizontal_range (as Decimal number) | *not set* | Decimal number |  | 
| input | *not set* | Keyed set of strings |  | 
| input (as Named set of objects) | *not set* | Key/item pairs of [Input (Legacy Molang Expression)](#legacy-molang-expression) items |  | 
| input (as Decimal number) | *not set* | Decimal number |  | 
| nodes | *not set* | Object |  | 
| type | *not set* | [Type](#type-choices) choices |  | 

### Legacy Molang Expression

#### Legacy Molang Expression Properties

**JSON path:** `horizontal_range`

|Name       |Default Value |Type |Description |
|:----------|:-------------|:----|:-----------|
| expression | *not set* | String |  | 
| version | *not set* | Integer number |  | 

### Type choices

|Value       |Title |Description |
|:-----------|:-----|:-----------|
| linear | Linear | |