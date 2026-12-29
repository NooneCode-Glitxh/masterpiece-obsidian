---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Commands/commands/allowlist.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# `/allowlist` Command
Manages the server allowlist.

<table>
  <tr>
    <th>Aliases</th>
    <td>/whitelist</td>
  </tr>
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
### Action
`/allowlist <action: AllowListAction> [name: string]`

The overload must include an action.

## Arguments
- `action`: AllowListAction
Required. Adding a player, removing a player, reloading the allowlist, or listing all players on it.
- `name`: string
Optional. The players on the allowlist. Must be a valid player name.

## Enums
### `AllowListAction`
May be type `add`, `list`, `off`, `on`, `reload`, or `remove.`

#### Values
- `add`
Adds a player to the allowlist if they are not included.
- `remove`
Removes a player from the allowlist if they are on it.
- `off`
Disables the allowlist.
- `list`
List the player names, uuids, or xuids.
- `reload`
Reloads the allowlist file.
- `on`
Enables the allowlist.
