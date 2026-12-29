---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Commands/commands/tellraw.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# `/tellraw` Command
Sends a JSON message to players.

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
### Tell raw
`/tellraw <target: target> <raw json message: json>`

`Tell` a target `player` a JSON `message`.

## Arguments
- `raw json message`: json
`JSON` that specifies the message to send.
- `target`: target
A `string` or [`target selector`](https://learn.microsoft.com/minecraft/creator/documents/commandsintroduction#target-selectors) to identify the player to tell.
