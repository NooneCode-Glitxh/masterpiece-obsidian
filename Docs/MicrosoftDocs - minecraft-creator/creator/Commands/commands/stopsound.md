---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Commands/commands/stopsound.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# `/stopsound` Command
Stops a sound.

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
### Stop sound
`/stopsound <player: target> [sound: string]`

Stop a sound for a `player` with an optional `sound` `string` .

## Arguments
- `player`: target
A player name `string` or [`target selector`](https://learn.microsoft.com/minecraft/creator/documents/commandsintroduction#target-selectors) to identify the player.
- `sound`: string
A `string` from the sound `enum` of the sound to stop.
