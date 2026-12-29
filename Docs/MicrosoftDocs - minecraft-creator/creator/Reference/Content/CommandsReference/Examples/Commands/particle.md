---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/CommandsReference/Examples/Commands/particle.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# `/particle` Command

Creates a particle emitter.

| | |
|:---|:---|
| **Permission Level** | Game Directors |
| **Requires Cheats** | Yes |

## Syntax Overview

`/particle <effect: id> [position: x y z]`

## Usage

`/particle <effect: id> [position: x y z]`

Create a `particle` emitter with a required `effect` and optional `position`.

| Argument | Type | Required | Description |
|:---------|:-----|:---------|:------------|
| effect | [id](../CommandTypes/type_id.md) | Required | A `string` that specifies the particle to create. |
| position | [x y z](../CommandTypes/type_position_float.md) | Optional | A `vector` with `[x y z]` coordinates that specifies where to make the particle. Default: the position of the executor. |

## Arguments Reference

| Argument | Type | Description |
|:---------|:-----|:------------|
| effect | [id](../CommandTypes/type_id.md) | A `string` that specifies the particle to create. |
| position | [x y z](../CommandTypes/type_position_float.md) | A `vector` with `[x y z]` coordinates that specifies where to make the particle. Default: the position of the executor. |
