---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/MolangReference/Examples/MolangConcepts/QueryFunctions/query_surface_particle_color.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# Molang Documentation - minecraft:query_surface_particle_color

Returns the particle color for the block located in the surface below the entity (scanned up to 10 blocks down). The struct contains '.r' '.g' '.b' and '.a' members, each 0.0 to 1.0. If no entity is specified or if no surface is found, each member value is set to 0.0. Available on the Client (Resource Packs) only.
