---
type: guide
from: "BabylonJS/Documentation"
source: "https://github.com/BabylonJS/Documentation/blob/HEAD/content/features/featuresDeepDive/particles/particle_system.md"
licence: "Apache 2.0"
trust: project docs
made: build.py
---
---
title: Particle System
image: 
description: Learn all about the particle system in Babylon.js.
keywords: diving deeper, particles, particle system
further-reading:
video-overview:
video-content:
---

The particle system uses small 2D sprites that may be animated and always face the camera to simulate effects such as smoke or abstract visual forms such as glitter and fairy dust. The clouds of particles produced can be controlled with a wide range of properties including size, lifetime, emission rates, region, and power. Gravity can also be added to the particles.

![Particles](/img/features/particle0.webp)  

From Babylon.js v3.2, when the browser supports WebGL2, GPU particles are available. These make full use of the GPU, though there are some restrictions on their use. When WebGL2 is not available, the *GPUParticleSystem* will fall back to the *ParticleSystem* automatically.
