---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/ParticlesReference/Examples/ParticleComponents/emitter_initialization.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# Particles Documentation - minecraft:emitter_initialization

Defines Molang expressions that run when the emitter is created and on each update. Useful for initializing and updating emitter variables.


## Emitter Initialization Properties

|Name       |Default Value |Type |Description |
|:----------|:-------------|:----|:-----------|
| creation_expression | 0 | Molang | Molang expression run once when the emitter is created. Use this to initialize variables. | 
| creation_expression (as Named set of objects) | *not set* | Key/item pairs of [Creation Expression (Legacy Molang Expression)](#legacy-molang-expression) items |  | 
| creation_expression (as Decimal number) | *not set* | Decimal number |  | 
| per_update_expression | 0 | Molang | Molang expression run each frame while the emitter is active. Use this to update variables based on time or other conditions. | 
| per_update_expression (as Named set of objects) | *not set* | Key/item pairs of [Per Update Expression (Legacy Molang Expression)](#legacy-molang-expression) items |  | 
| per_update_expression (as Decimal number) | *not set* | Decimal number |  | 

### Legacy Molang Expression

#### Legacy Molang Expression Properties

**JSON path:** `creation_expression`

|Name       |Default Value |Type |Description |
|:----------|:-------------|:----|:-----------|
| expression | *not set* | String |  | 
| version | *not set* | Integer number |  | 