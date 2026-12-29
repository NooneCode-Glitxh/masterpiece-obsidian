---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Commands/commands/give.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# `/give` Command
Gives an item to a player.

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
### Give item to target
`/give <player: target> <itemName: Item> [amount: int] [data: int] [components: json]`

Give a set of players selected via a target selector an item.

## Arguments
- `amount`: int
Amount to give to player.
Default: `1`.
- `components`: json
Optional. Specify if the item has components to call required component events.
- `data`: int
Optional. Fireworks related `data` required to give a firework type item.
- `itemName`: [Item](../enums/Item.md)
An `enum` of the type of item to give.
- `player`: target
A player name `string` or [`target selector`](https://learn.microsoft.com/minecraft/creator/documents/commandsintroduction#target-selectors) to identify the player.
