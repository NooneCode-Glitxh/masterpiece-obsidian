---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/CommandsReference/Examples/Commands/wsserver.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# `/wsserver` Command

Attempts to connect to the websocket server on the provided URL.

**Aliases:** `/connect`

| | |
|:---|:---|
| **Permission Level** | Admin |
| **Requires Cheats** | Yes |

## Syntax Overview

`/wsserver <serverUri: rawtext>`

## Usage

`/wsserver <serverUri: rawtext>`

`Connect` to a given `websocket server URI`.

| Argument | Type | Required | Description |
|:---------|:-----|:---------|:------------|
| serverUri | [rawtext](../CommandTypes/type_rawtext.md) | Required | A `URI` of the server to connect to. Or use an empty `string` to disconnect. |

## Arguments Reference

| Argument | Type | Description |
|:---------|:-----|:------------|
| serverUri | [rawtext](../CommandTypes/type_rawtext.md) | A `URI` of the server to connect to. Or use an empty `string` to disconnect. |
