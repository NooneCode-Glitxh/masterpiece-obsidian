---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/MolangReference/Examples/MolangConcepts/QueryFunctions/query_surface_particle_texture_coordinate.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# Molang Documentation - minecraft:query_surface_particle_texture_coordinate

Returns the texture coordinate for generating particles for the block located in the surface below the entity (scanned up to 10 blocks down) in a structure with 'u' and 'v' keys. If no entity is specified or if no surface is found, u and v will be 0.0. Available on the Client (Resource Packs) only.
