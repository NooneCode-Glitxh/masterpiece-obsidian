---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Commands/commands/xp.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# `/xp` Command
Adds or removes player experience.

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
### Add XP
`/xp <amount: int> [player: target]`

`Add` a given positive `integer` amount of `xp` to the target `player`.

### Remove XP
`/xp <amount: int> [player: target]`

`Remove` a given negative `integer` amount of `xp` from the target `player`.

## Arguments
- `amount`: int
An `integer` of the experience to add to the player. May only be negative to remove xp.
- `player`: target
A player name `string` or [`target selector`](https://learn.microsoft.com/minecraft/creator/documents/commandsintroduction#target-selectors) to identify the player who should receive or lose xp.
