---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/CommandsReference/Examples/Commands/inputpermission.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# `/inputpermission` Command

Optionally enables or disables input permissions for a player.

| | |
|:---|:---|
| **Permission Level** | Game Directors |
| **Requires Cheats** | Yes |

## Syntax Overview

`/inputpermission <option: option_set> <targets: target> <permission: permission> <state: state>`

`/inputpermission <option: option_set> <targets: target> <permission: permission> [state: state]`

## Usage

### Set input permission

`/inputpermission <option: option_set> <targets: target> <permission: permission> <state: state>`

Sets the input permission for the selection to a state.

| Argument | Type | Required | Description |
|:---------|:-----|:---------|:------------|
| option | option_set | Required |  |
| targets | [target](../CommandTypes/type_selection.md) | Required |  |
| permission | permission | Required |  |
| state | state | Required |  |

### Query input permission

`/inputpermission <option: option_set> <targets: target> <permission: permission> [state: state]`

Retrieves the permissions of entities that match the selection.

| Argument | Type | Required | Description |
|:---------|:-----|:---------|:------------|
| option | option_set | Required |  |
| targets | [target](../CommandTypes/type_selection.md) | Required |  |
| permission | permission | Required |  |
| state | state | Optional |  |

## Arguments Reference

| Argument | Type | Description |
|:---------|:-----|:------------|
| option | option_set |  |
| permission | permission |  |
| state | state |  |
| targets | [target](../CommandTypes/type_selection.md) |  |
