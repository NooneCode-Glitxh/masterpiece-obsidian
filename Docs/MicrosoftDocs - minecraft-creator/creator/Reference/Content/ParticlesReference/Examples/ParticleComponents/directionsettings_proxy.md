---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/ParticlesReference/Examples/ParticleComponents/directionsettings_proxy.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# Particles Documentation - minecraft:directionsettings_proxy

Controls the initial direction and velocity of emitted particles. Direction settings determine whether particles spray outward from the emitter, inward toward its center, or follow a custom vector defined by Molang expressions. This affects effects like explosions (outward), implosions (inward), or directional streams like breath attacks and water flows.


## Client Particles DirectionSettings Proxy Properties

|Name       |Default Value |Type |Description |
|:----------|:-------------|:----|:-----------|
| custom_direction | *not set* | Keyed set of strings |  | 
| custom_direction (as Named set of objects) | *not set* | Key/item pairs of [Custom Direction (Legacy Molang Expression)](#legacy-molang-expression) items |  | 
| custom_direction (as Decimal number) | *not set* | Decimal number |  | 
| min_speed_threshold | 0 | Decimal number |  | 
| mode | *not set* | [Mode](#mode-choices) choices |  | 

### Legacy Molang Expression

#### Legacy Molang Expression Properties

**JSON path:** `custom_direction`

|Name       |Default Value |Type |Description |
|:----------|:-------------|:----|:-----------|
| expression | *not set* | String |  | 
| version | *not set* | Integer number |  | 

### Mode choices

|Value       |Title |Description |
|:-----------|:-----|:-----------|
| custom | Custom | |
| derive_from_velocity | Derive from velocity | |