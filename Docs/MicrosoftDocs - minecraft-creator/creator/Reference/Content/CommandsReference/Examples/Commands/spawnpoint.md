---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/CommandsReference/Examples/Commands/spawnpoint.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# `/spawnpoint` Command

Sets the spawn point for a player.

| | |
|:---|:---|
| **Permission Level** | Game Directors |
| **Requires Cheats** | Yes |

## Syntax Overview

`/spawnpoint [player: target] [spawnPos: x y z]`

## Usage

`/spawnpoint [player: target] [spawnPos: x y z]`

Sets the `spawn position` for a `player`.

| Argument | Type | Required | Description |
|:---------|:-----|:---------|:------------|
| player | [target](../CommandTypes/type_selection.md) | Optional | A player name `string` or [`target selector`](https://learn.microsoft.com/minecraft/creator/documents/commandsintroduction#target-selectors) to identify the player. |
| spawnPos | [x y z](../CommandTypes/type_position_float.md) | Optional | A `vector` [x y z] of `floats` that defines the player's new spawn point. |

## Arguments Reference

| Argument | Type | Description |
|:---------|:-----|:------------|
| player | [target](../CommandTypes/type_selection.md) | A player name `string` or [`target selector`](https://learn.microsoft.com/minecraft/creator/documents/commandsintroduction#target-selectors) to identify the player. |
| spawnPos | [x y z](../CommandTypes/type_position_float.md) | A `vector` [x y z] of `floats` that defines the player's new spawn point. |
