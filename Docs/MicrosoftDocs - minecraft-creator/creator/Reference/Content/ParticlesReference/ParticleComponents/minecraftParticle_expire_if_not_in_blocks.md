---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/ParticlesReference/ParticleComponents/minecraftParticle_expire_if_not_in_blocks.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# Particle Documentation - Particle Expire If Not In Blocks component

Particles expire when in a block of the type not in the list.

> [!NOTE]
> This component can exist alongside `particle_lifetime_expression`.

```json
"minecraft:particle_expire_if_not_in_blocks" [
    // minecraft block names, e.g. 'minecraft:water', 'minecraft:air'
    // these are typically the same name as in the /setblock command
    // except for the minecraft: prefix
    "blockname1",
    "blockname2",
    ...
],
```
