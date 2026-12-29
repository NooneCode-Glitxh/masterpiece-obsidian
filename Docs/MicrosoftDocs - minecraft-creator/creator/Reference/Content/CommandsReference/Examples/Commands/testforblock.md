---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/CommandsReference/Examples/Commands/testforblock.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# `/testforblock` Command

Tests whether a certain block is in a specific location.

| | |
|:---|:---|
| **Permission Level** | Game Directors |
| **Requires Cheats** | Yes |

## Syntax Overview

`/testforblock <position: x y z> <tileName: Block> [blockStates: block_state_array]`

## Usage

`/testforblock <position: x y z> <tileName: Block> [blockStates: block_state_array]`

Test for a `block name` in a `vector` position with optional `block states`.

| Argument | Type | Required | Description |
|:---------|:-----|:---------|:------------|
| position | [x y z](../CommandTypes/type_position.md) | Required | Required. A `vector` of the location the block to test. |
| tileName | [Block](../CommandTypes/type_block.md) | Required | Required. An `enum` of the block to test for. |
| blockStates | block_state_array | Optional | Optional. The `block states` to match when testing. |

## Arguments Reference

| Argument | Type | Description |
|:---------|:-----|:------------|
| blockStates | block_state_array | Optional. The `block states` to match when testing. |
| position | [x y z](../CommandTypes/type_position.md) | Required. A `vector` of the location the block to test. |
| tileName | [Block](../CommandTypes/type_block.md) | Required. An `enum` of the block to test for. |
