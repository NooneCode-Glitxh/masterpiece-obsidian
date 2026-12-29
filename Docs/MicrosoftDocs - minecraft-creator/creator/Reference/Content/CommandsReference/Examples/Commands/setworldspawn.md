---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/CommandsReference/Examples/Commands/setworldspawn.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# `/setworldspawn` Command

Sets the location where new players or players who die will spawn in the world.

| | |
|:---|:---|
| **Permission Level** | Game Directors |
| **Requires Cheats** | Yes |

## Syntax Overview

`/setworldspawn [spawnPoint: x y z]`

## Usage

`/setworldspawn [spawnPoint: x y z]`

Set the `world spawn` at an `[x y z]` location.

| Argument | Type | Required | Description |
|:---------|:-----|:---------|:------------|
| spawnPoint | [x y z](../CommandTypes/type_position_float.md) | Optional | A `vector` [x y z] with `float` numbers that defines the world spawn. |

## Arguments Reference

| Argument | Type | Description |
|:---------|:-----|:------------|
| spawnPoint | [x y z](../CommandTypes/type_position_float.md) | A `vector` [x y z] with `float` numbers that defines the world spawn. |
