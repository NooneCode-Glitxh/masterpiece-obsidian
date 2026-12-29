---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/ParticlesReference/Examples/ParticleComponents/particle_motion_collision.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# Particles Documentation - minecraft:particle_motion_collision

Enables particle collision with world geometry. Configure collision radius, bounce coefficient (how much velocity is retained), friction to slow sliding, and whether to expire on impact. Essential for physical particles like rain hitting ground, debris bouncing off surfaces, or arrows embedding in blocks.


## Client Particles Particle Motion Collision Properties

|Name       |Default Value |Type |Description |
|:----------|:-------------|:----|:-----------|
| coefficient_of_restitution | 0 | Decimal number |  | 
| collision_drag | 0 | Decimal number |  | 
| collision_radius | *not set* | Decimal number |  | 
| enabled | 1 | Keyed set of strings |  | 
| enabled (as Named set of objects) | *not set* | Key/item pairs of [Enabled (Legacy Molang Expression)](#legacy-molang-expression) items |  | 
| enabled (as Decimal number) | *not set* | Decimal number |  | 
| events (Collision Event) | *not set* | Array of [Events](#events) items |  | 
| events (Events) | *not set* | [Events (Events)](#events-events) item |  | 
| expire_on_contact | false | Boolean true/false |  | 

### Legacy Molang Expression

#### Legacy Molang Expression Properties

**JSON path:** `enabled`

|Name       |Default Value |Type |Description |
|:----------|:-------------|:----|:-----------|
| expression | *not set* | String |  | 
| version | *not set* | Integer number |  | 

### Events

#### Collision Event Properties

**JSON path:** `events`

|Name       |Default Value |Type |Description |
|:----------|:-------------|:----|:-----------|
| event | *not set* | String |  | 
| min_speed | *not set* | Decimal number |  | 

### Events (Events)

Same structure as [Events](#events).
