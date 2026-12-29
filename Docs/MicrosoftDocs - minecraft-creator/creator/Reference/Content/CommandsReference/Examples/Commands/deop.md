---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/CommandsReference/Examples/Commands/deop.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# `/deop` Command

Revokes operator status from a player.

| | |
|:---|:---|
| **Permission Level** | Admin |
| **Requires Cheats** | No |

## Syntax Overview

`/deop <player: target>`

## Usage

`/deop <player: target>`

Revoke operator status from a player.

| Argument | Type | Required | Description |
|:---------|:-----|:---------|:------------|
| player | [target](../CommandTypes/type_selection.md) | Required | Required. Specifies which player to remove operator from. A player name `string` or [`target selector`](https://learn.microsoft.com/minecraft/creator/documents/commandsintroduction#target-selectors) to identify the player. |

## Arguments Reference

| Argument | Type | Description |
|:---------|:-----|:------------|
| player | [target](../CommandTypes/type_selection.md) | Required. Specifies which player to remove operator from. A player name `string` or [`target selector`](https://learn.microsoft.com/minecraft/creator/documents/commandsintroduction#target-selectors) to identify the player. |
