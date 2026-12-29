---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/CommandsReference/Examples/Commands/playanimation.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# `/playanimation` Command

Makes one or more entities play a one-off animation.

| | |
|:---|:---|
| **Permission Level** | Game Directors |
| **Requires Cheats** | Yes |

## Syntax Overview

`/playanimation <entity: target> <animation: id> [next_state: id] [blend_out_time: float] [stop_expression: id] [controller: id]`

## Usage

`/playanimation <entity: target> <animation: id> [next_state: id] [blend_out_time: float] [stop_expression: id] [controller: id]`

Play an animation with an entity and animation chosen, and optional next state, blend out time, stop expression, and controller.

| Argument | Type | Required | Description |
|:---------|:-----|:---------|:------------|
| entity | [target](../CommandTypes/type_selection.md) | Required | Required. A `string` or [`target selector`](https://learn.microsoft.com/minecraft/creator/documents/commandsintroduction#target-selectors) to identify the entity. |
| animation | [id](../CommandTypes/type_id.md) | Required | Required. A `string` that is a single word or quoted `string` that refers to an animation name or an animation JSON file in a resource pack. |
| next_state | [id](../CommandTypes/type_id.md) | Optional |  |
| blend_out_time | [float](../CommandTypes/type_val.md) | Optional |  |
| stop_expression | [id](../CommandTypes/type_id.md) | Optional |  |
| controller | [id](../CommandTypes/type_id.md) | Optional | Optional. A `string` that is an animation controller name or a new file defined in a resource pack. |

## Arguments Reference

| Argument | Type | Description |
|:---------|:-----|:------------|
| animation | [id](../CommandTypes/type_id.md) | Required. A `string` that is a single word or quoted `string` that refers to an animation name or an animation JSON file in a resource pack. |
| blend_out_time | [float](../CommandTypes/type_val.md) |  |
| controller | [id](../CommandTypes/type_id.md) | Optional. A `string` that is an animation controller name or a new file defined in a resource pack. |
| entity | [target](../CommandTypes/type_selection.md) | Required. A `string` or [`target selector`](https://learn.microsoft.com/minecraft/creator/documents/commandsintroduction#target-selectors) to identify the entity. |
| next_state | [id](../CommandTypes/type_id.md) |  |
| stop_expression | [id](../CommandTypes/type_id.md) |  |
