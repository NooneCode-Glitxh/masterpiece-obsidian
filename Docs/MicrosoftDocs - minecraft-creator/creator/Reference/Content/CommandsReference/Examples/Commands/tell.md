---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/CommandsReference/Examples/Commands/tell.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# `/tell` Command

Sends a private message to one or more players.

**Aliases:** `/w`, `/msg`

| | |
|:---|:---|
| **Permission Level** | Any |
| **Requires Cheats** | No |

## Syntax Overview

`/tell <target: target> <message: message_root>`

## Usage

`/tell <target: target> <message: message_root>`

`Tell` a target `player` a `message`.

| Argument | Type | Required | Description |
|:---------|:-----|:---------|:------------|
| target | [target](../CommandTypes/type_selection.md) | Required | A `string` or [`target selector`](https://learn.microsoft.com/minecraft/creator/documents/commandsintroduction#target-selectors) to identify the player to tell. |
| message | [message_root](../CommandTypes/type_message_root.md) | Required | A `string` of the message. |

## Arguments Reference

| Argument | Type | Description |
|:---------|:-----|:------------|
| message | [message_root](../CommandTypes/type_message_root.md) | A `string` of the message. |
| target | [target](../CommandTypes/type_selection.md) | A `string` or [`target selector`](https://learn.microsoft.com/minecraft/creator/documents/commandsintroduction#target-selectors) to identify the player to tell. |
