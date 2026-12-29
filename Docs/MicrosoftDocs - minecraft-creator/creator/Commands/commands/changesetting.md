---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Commands/commands/changesetting.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# `/changesetting` Command
Changes a setting on the dedicated server while it's running.

<table>
  <tr>
    <th>Permission Level</th>
    <td>Owner</td>
  </tr>
  <tr>
    <th>Requires Cheats?</th>
    <td>Yes</td>
  </tr>
</table>

## Usage
### Allow-cheats
`/changesetting allow-cheats <value: Boolean>`

Allows cheats using `Boolean` .

### Difficulty (difficulty value)
`/changesetting difficulty <value: Difficulty>`

Changes difficulty using difficulty value from the [Difficulty enum](../enums/Difficulty.md).

### Difficulty (integer value)
`/changesetting difficulty <value: int>`

Changes difficulty using difficulty `integer` from the [Difficulty enum](../enums/Difficulty.md).

## Arguments
- `value`: [Boolean](../enums/Boolean.md)
Boolean value
- `value`: [Difficulty](../enums/Difficulty.md)
Difficulty value
- `value`: int
Integer value
