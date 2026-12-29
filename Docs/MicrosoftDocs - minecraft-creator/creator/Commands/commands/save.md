---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Commands/commands/save.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# `/save` Command
Control or check how the game saves data to disk. This command is for use on a dedicated server only.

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
### Save
`/save <mode: SaveMode>`

Save the current game.

## Arguments
- `mode`: SaveMode
Either `save-all` or `save-all flush` to save chunks to server immediately. This freezes the servers.

## Enums
### `SaveMode`
An `enum` of either `disk` to save structure to the world database which persists between game loads, or `memory` that temporarily saves the structure.
Default: `memory`.

#### Values
- `query`
Query
- `hold`
Hold
- `resume`
Resume
