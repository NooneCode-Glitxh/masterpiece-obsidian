---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/CommandsReference/Examples/Commands/aimassist.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# `/aimassist` Command

Enable Aim Assist.

| | |
|:---|:---|
| **Permission Level** | Game Directors |
| **Requires Cheats** | Yes |

## Sub-commands

- [**set**](#set)
- [**clear**](#clear)

## set

`/aimassist <players: target> set [x angle: float] [y angle: float] [max distance: float] [target mode: aimassisttargetmode] [preset id: id]`

| Argument | Type | Required | Description |
|:---------|:-----|:---------|:------------|
| players | [target](../CommandTypes/type_selection.md) | Required |  |
| x angle | [float](../CommandTypes/type_val.md) | Optional |  |
| y angle | [float](../CommandTypes/type_val.md) | Optional |  |
| max distance | [float](../CommandTypes/type_val.md) | Optional |  |
| target mode | aimassisttargetmode | Optional |  |
| preset id | [id](../CommandTypes/type_id.md) | Optional |  |

## clear

`/aimassist <players: target> clear`

| Argument | Type | Required | Description |
|:---------|:-----|:---------|:------------|
| players | [target](../CommandTypes/type_selection.md) | Required |  |

## Arguments Reference

| Argument | Type | Description |
|:---------|:-----|:------------|
| max distance | [float](../CommandTypes/type_val.md) |  |
| players | [target](../CommandTypes/type_selection.md) |  |
| preset id | [id](../CommandTypes/type_id.md) |  |
| target mode | aimassisttargetmode |  |
| x angle | [float](../CommandTypes/type_val.md) |  |
| y angle | [float](../CommandTypes/type_val.md) |  |
