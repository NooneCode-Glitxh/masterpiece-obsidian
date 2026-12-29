---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/VisualReference/block_reference.v1.10.0.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# Visuals Documentation - minecraft:block_reference.v1.10.0

Defines a block reference object as used by resource pack client definitions (format_version 1.10.0).


## Block Reference (v1.10.0) Properties

|Name       |Default Value |Type |Description |
|:----------|:-------------|:----|:-----------|
| name | *not set* | String |  | 
| states | *not set* | [States](#states) item |  | 

### States

#### States Properties

**JSON path:** `states`

|Name       |Default Value |Type |Description |
|:----------|:-------------|:----|:-----------|
| \w*:?\w+ | *not set* | Boolean true/false |  | 
| \w*:?\w+ (as Integer number) | *not set* | Integer number |  | 
| \w*:?\w+ (as String) | *not set* | String |  | 