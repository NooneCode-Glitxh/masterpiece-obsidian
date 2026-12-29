---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/CommandsReference/Examples/Commands/op.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# `/op` Command

Grants operator status to a player.

| | |
|:---|:---|
| **Permission Level** | Admin |
| **Requires Cheats** | No |

## Syntax Overview

`/op <player: target>`

## Usage

`/op <player: target>`

Give a target `player` operator status.

| Argument | Type | Required | Description |
|:---------|:-----|:---------|:------------|
| player | [target](../CommandTypes/type_selection.md) | Required | Required. A player name `string` or [`target selector`](https://learn.microsoft.com/minecraft/creator/documents/commandsintroduction#target-selectors) to identify the player. |

## Arguments Reference

| Argument | Type | Description |
|:---------|:-----|:------------|
| player | [target](../CommandTypes/type_selection.md) | Required. A player name `string` or [`target selector`](https://learn.microsoft.com/minecraft/creator/documents/commandsintroduction#target-selectors) to identify the player. |
