---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Commands/commands/gamemode.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# `/gamemode` Command
Sets a player's game mode. See more in the [Popular Commands documentation](https://learn.microsoft.com/minecraft/creator/documents/commandspopularcommands#gamemode).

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
### Set game mode with enum
`/gamemode <gameMode: GameMode> [player: target]`

Set a player's game mode using the gamemode `enum`.

### Set game mode with integer
`/gamemode <gameMode: int> [player: target]`

Set a player's game mode using an `integer`.

## Arguments
- `gameMode`: GameMode
Game mode enum
- `gameMode`: int
Game mode integer
- `player`: target
A player name `string` or [`target selector`](https://learn.microsoft.com/minecraft/creator/documents/commandsintroduction#target-selectors) to identify the player.

## Enums
### `GameMode`
The game mode.

#### Values
- `default`
Default
- `creative`
Creative
- `spectator`
Spectator
- `survival`
Survival
- `adventure`
Adventure
- `d`
d for Default
- `c`
c for Creative
- `s`
s for Survival
- `a`
a for Adventure
