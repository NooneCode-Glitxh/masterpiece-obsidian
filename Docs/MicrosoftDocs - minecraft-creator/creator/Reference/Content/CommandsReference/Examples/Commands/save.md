---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/CommandsReference/Examples/Commands/save.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# `/save` Command

Control or check how the game saves data to disk. This command is for use on a dedicated server only.

| | |
|:---|:---|
| **Permission Level** | Owner |
| **Requires Cheats** | Yes |

## Syntax Overview

`/save <mode: savemode>`

## Usage

`/save <mode: savemode>`

Save the current game.

| Argument | Type | Required | Description |
|:---------|:-----|:---------|:------------|
| mode | savemode | Required | Either `save-all` or `save-all flush` to save chunks to server immediately. This freezes the servers. |

## Arguments Reference

| Argument | Type | Description |
|:---------|:-----|:------------|
| mode | savemode | Either `save-all` or `save-all flush` to save chunks to server immediately. This freezes the servers. |
