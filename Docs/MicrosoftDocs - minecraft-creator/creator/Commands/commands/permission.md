---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Commands/commands/permission.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# `/permission` Command
Reloads and applies permissions. This command is for use on a dedicated server only.

<table>
  <tr>
    <th>Aliases</th>
    <td>/ops</td>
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
### Permission
`/permission <action: PermissionsAction>`

Call a `permission` `action`.

## Arguments
- `action`: PermissionsAction
Either `list` to list the permissions, `set` to set their permissions, or `reload` to reload a server's permissions file.

## Enums
### `PermissionsAction`
Enum of Permission Actions

#### Values
- `list`
List
- `reload`
Reload
