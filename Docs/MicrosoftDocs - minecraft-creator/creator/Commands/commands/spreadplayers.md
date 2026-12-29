---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Commands/commands/spreadplayers.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# `/spreadplayers` Command
Teleports entities to random locations.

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
### Spread players
`/spreadplayers <x: rotation> <z: rotation> <spreadDistance: float> <maxRange: float> <victim: target> [maxHeight: rotation]`

Spawn players at a particular `x` and `z` rotation with a defined `distance`, `max range`, and `players`.

## Arguments
- `maxHeight`: rotation
The maximum height that players can spawn.
Default: `0.0`.
- `maxRange`: float
The furthest distance that players can spawn from each other.
Default: `0.0`.
- `spreadDistance`: float
The distance between players when they spawn.
Default: `0.0`.
- `victim`: target
A player name `string` or [`target selector`](https://learn.microsoft.com/minecraft/creator/documents/commandsintroduction#target-selectors) to identify the player.
- `x`: rotation
The initial `x` position of the player.
- `z`: rotation
The initial `z` position of the player.
