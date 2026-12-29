---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Commands/commands/spawnpoint.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# `/spawnpoint` Command
Sets the spawn point for a player.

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
### Spawn point
`/spawnpoint [player: target] [spawnPos: x y z]`

Sets the `spawn position` for a `player`.

## Arguments
- `player`: target
A player name `string` or [`target selector`](https://learn.microsoft.com/minecraft/creator/documents/commandsintroduction#target-selectors) to identify the player.
- `spawnPos: x y z`: position
A `vector` [x y z] of `floats` that defines the player's new spawn point.
