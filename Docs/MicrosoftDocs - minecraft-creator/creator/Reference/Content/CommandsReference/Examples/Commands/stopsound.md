---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/CommandsReference/Examples/Commands/stopsound.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# `/stopsound` Command

Stops a sound.

| | |
|:---|:---|
| **Permission Level** | Game Directors |
| **Requires Cheats** | Yes |

## Syntax Overview

`/stopsound <player: target> [sound: id]`

## Usage

`/stopsound <player: target> [sound: id]`

Stop a sound for a `player` with an optional `sound` `string` .

| Argument | Type | Required | Description |
|:---------|:-----|:---------|:------------|
| player | [target](../CommandTypes/type_selection.md) | Required | A player name `string` or [`target selector`](https://learn.microsoft.com/minecraft/creator/documents/commandsintroduction#target-selectors) to identify the player. |
| sound | [id](../CommandTypes/type_id.md) | Optional | A `string` from the sound `enum` of the sound to stop. |

## Arguments Reference

| Argument | Type | Description |
|:---------|:-----|:------------|
| player | [target](../CommandTypes/type_selection.md) | A player name `string` or [`target selector`](https://learn.microsoft.com/minecraft/creator/documents/commandsintroduction#target-selectors) to identify the player. |
| sound | [id](../CommandTypes/type_id.md) | A `string` from the sound `enum` of the sound to stop. |
