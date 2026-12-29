---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/ParticlesReference/Examples/ParticleComponents/particle_curve_bezier_chain_node_proxy.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# Particles Documentation - minecraft:particle_curve_bezier_chain_node_proxy

Defines a control point in a bezier chain curve, specifying position and slope at that point. Multiple nodes chain together to create smooth curves for animating particle properties over time. Each node's slope controls how smoothly values transition to neighboring nodes, enabling organic motion like bobbing, pulsing, or easing effects.


## Client Particles Particle Curve Bezier Chain Node Proxy Properties

|Name       |Default Value |Type |Description |
|:----------|:-------------|:----|:-----------|
| left_slope | *not set* | Decimal number |  | 
| left_value | *not set* | Decimal number |  | 
| right_slope | *not set* | Decimal number |  | 
| right_value | *not set* | Decimal number |  | 
| slope | *not set* | Decimal number |  | 
| value | *not set* | Decimal number |  | 