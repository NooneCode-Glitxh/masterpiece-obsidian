---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Commands/commands/testforblock.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# `/testforblock` Command
Tests whether a certain block is in a specific location.

<table>
  <tr>
    <th>Permission Level</th>
    <td>Game Directors</td>
  </tr>
  <tr>
    <th>Requires Cheats?</th>
    <td>Yes</td>
  </tr>
</table>

## Usage
### Test for block, optional block state
`/testforblock <position: x y z> <tileName: Block> [blockStates: block properties]`

Test for a `block name` in a `vector` position with optional `block states`.

## Arguments
- `blockStates`: block properties
Optional. The `block states` to match when testing.
- `position: x y z`: position
Required. A `vector` of the location the block to test.
- `tileName`: [Block](../enums/Block.md)
Required. An `enum` of the block to test for.
