---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Commands/commands/kick.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# `/kick` Command
Kicks a player from the server.

<table>
  <tr>
    <th>Permission Level</th>
    <td>Game Directors</td>
  </tr>
  <tr>
    <th>Requires Cheats?</th>
    <td>No</td>
  </tr>
</table>

## Usage
### Kick player, with reason
`/kick <name: target> <reason: message>`

Kick a player with `name` and `reason`.

## Arguments
- `name`: target
A player name `string` or [`target selector`](https://learn.microsoft.com/minecraft/creator/documents/commandsintroduction#target-selectors) to identify the player.
- `reason`: message
A `message` in plain text that explains why player was kicked.
Default: `Kicked by an operator`.
