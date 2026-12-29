---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Commands/commands/setmaxplayers.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# `/setmaxplayers` Command
Sets the maximum number of players for this game session.

<table>
  <tr>
    <th>Permission Level</th>
    <td>Host</td>
  </tr>
  <tr>
    <th>Requires Cheats?</th>
    <td>Yes</td>
  </tr>
</table>

## Usage
### Set max players
`/setmaxplayers <maxPlayers: int>`

Set the maximum number of players for this game session.

## Arguments
- `maxPlayers`: int
An `integer` that defines the new max number of players. Subject to the maximum number of connections the game allows.
