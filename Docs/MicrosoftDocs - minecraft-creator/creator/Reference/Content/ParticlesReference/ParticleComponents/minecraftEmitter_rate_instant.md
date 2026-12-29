---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/ParticlesReference/ParticleComponents/minecraftEmitter_rate_instant.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# Particle Documentation - Emitter Rate Instant component

All particles come out at once, then no more unless the emitter loops.

```json
"minecraft:emitter_rate_instant": {
    // this many particles are emitted at once
    // evaluated once per particle emitter loop
    "num_particles": <float/molang> <default:10>
}
```
