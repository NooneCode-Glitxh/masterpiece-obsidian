---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/CommandsReference/Examples/Commands/mobevent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# `/mobevent` Command

Controls what mob events are allowed to run.

| | |
|:---|:---|
| **Permission Level** | Game Directors |
| **Requires Cheats** | Yes |

## Syntax Overview

`/mobevent <event: mobevent> [value: Boolean]`

## Usage

`/mobevent <event: mobevent> [value: Boolean]`

Call a `mob event` with an optional `Boolean` `value` to enable or disable the event.

| Argument | Type | Required | Description |
|:---------|:-----|:---------|:------------|
| event | mobevent | Required | Required. An `enum` that specifies the events to control or query. Must be one of the following: `minecraft:ender_dragon_event`, `minecraft:pillager_patrols_event`, `minecraft:wandering_trader_event`, or `events_enabled`. |
| value | [Boolean](../CommandTypes/type_boolean.md) | Optional | Optional. A `Boolean` that enables events (`true`) or disables them (`false`). Default: `false`. |

## Arguments Reference

| Argument | Type | Description |
|:---------|:-----|:------------|
| event | mobevent | Required. An `enum` that specifies the events to control or query. Must be one of the following: `minecraft:ender_dragon_event`, `minecraft:pillager_patrols_event`, `minecraft:wandering_trader_event`, or `events_enabled`. |
| value | [Boolean](../CommandTypes/type_boolean.md) | Optional. A `Boolean` that enables events (`true`) or disables them (`false`). Default: `false`. |
