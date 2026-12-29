---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Commands/commands/tag.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# `/tag` Command
Manages tags stored in entities.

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
### Add or remove tag
`/tag <entity: targets> <action: TagChangeAction> <name: TagValues>`

Add or remove a `tag` on an `entity`.

### List tags
`/tag <entity: targets> list`

List all `tags` on a given `entity`.

## Arguments
- `action`: TagChangeAction
Change the `tags` on an `entity` using the `TagChangeAction` Enums.
- `entity`: targets
The command's target.
- `name`: TagValues
The `tag` name.

## Enums
### `TagChangeAction`
Enum of Tag Change Actions

#### Values
- `add`
Add a `tag` to an `entity`.
- `remove`
Remove a `tag` from an entity.
