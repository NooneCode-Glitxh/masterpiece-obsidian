---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/CommandsReference/Examples/Commands/kick.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# `/kick` Command

Kicks a player from the server.

| | |
|:---|:---|
| **Permission Level** | Game Directors |
| **Requires Cheats** | No |

## Syntax Overview

`/kick <name: target> <reason: message_root>`

## Usage

`/kick <name: target> <reason: message_root>`

Kick a player with `name` and `reason`.

| Argument | Type | Required | Description |
|:---------|:-----|:---------|:------------|
| name | [target](../CommandTypes/type_selection.md) | Required | A player name `string` or [`target selector`](https://learn.microsoft.com/minecraft/creator/documents/commandsintroduction#target-selectors) to identify the player. |
| reason | [message_root](../CommandTypes/type_message_root.md) | Required | A `message` in plain text that explains why player was kicked. Default: `Kicked by an operator`. |

## Arguments Reference

| Argument | Type | Description |
|:---------|:-----|:------------|
| name | [target](../CommandTypes/type_selection.md) | A player name `string` or [`target selector`](https://learn.microsoft.com/minecraft/creator/documents/commandsintroduction#target-selectors) to identify the player. |
| reason | [message_root](../CommandTypes/type_message_root.md) | A `message` in plain text that explains why player was kicked. Default: `Kicked by an operator`. |
