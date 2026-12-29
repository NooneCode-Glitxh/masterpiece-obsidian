---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/CommandsReference/Examples/Commands/tellraw.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# `/tellraw` Command

Sends a JSON message to players.

| | |
|:---|:---|
| **Permission Level** | Game Directors |
| **Requires Cheats** | No |

## Syntax Overview

`/tellraw <target: target> <raw json message: json>`

## Usage

`/tellraw <target: target> <raw json message: json>`

`Tell` a target `player` a JSON `message`.

| Argument | Type | Required | Description |
|:---------|:-----|:---------|:------------|
| target | [target](../CommandTypes/type_selection.md) | Required | A `string` or [`target selector`](https://learn.microsoft.com/minecraft/creator/documents/commandsintroduction#target-selectors) to identify the player to tell. |
| raw json message | [json](../CommandTypes/type_json_object.md) | Required | `JSON` that specifies the message to send. |

## Arguments Reference

| Argument | Type | Description |
|:---------|:-----|:------------|
| raw json message | [json](../CommandTypes/type_json_object.md) | `JSON` that specifies the message to send. |
| target | [target](../CommandTypes/type_selection.md) | A `string` or [`target selector`](https://learn.microsoft.com/minecraft/creator/documents/commandsintroduction#target-selectors) to identify the player to tell. |
