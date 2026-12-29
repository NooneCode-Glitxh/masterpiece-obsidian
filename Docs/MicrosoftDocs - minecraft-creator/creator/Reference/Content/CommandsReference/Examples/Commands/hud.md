---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/CommandsReference/Examples/Commands/hud.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# `/hud` Command

Configures whether elements of the on-screen display (alternately known as the 'heads up display', or 'HUD') are visible on the screen.

| | |
|:---|:---|
| **Permission Level** | Game Directors |
| **Requires Cheats** | Yes |

## Syntax Overview

`/hud <target: target> <visible: hudvisibility> [hud_element: hudelement]`

## Usage

`/hud <target: target> <visible: hudvisibility> [hud_element: hudelement]`

Configures HUD element visibility for a selection of players.

| Argument | Type | Required | Description |
|:---------|:-----|:---------|:------------|
| target | [target](../CommandTypes/type_selection.md) | Required | Selector of the player(s) to toggle visibility for. |
| visible | hudvisibility | Required | State to change the HUD element visibility to. |
| hud_element | hudelement | Optional | Specific HUD element to configure visibility for. |

## Arguments Reference

| Argument | Type | Description |
|:---------|:-----|:------------|
| hud_element | hudelement | Specific HUD element to configure visibility for. |
| target | [target](../CommandTypes/type_selection.md) | Selector of the player(s) to toggle visibility for. |
| visible | hudvisibility | State to change the HUD element visibility to. |
