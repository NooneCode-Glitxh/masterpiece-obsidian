---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Commands/commands/event.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# `/event` Command
Triggers an event for the specified entity or entities.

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
### Event triggered for target
`/event entity <target: target> <eventName: EntityEvents>`

Trigger an event of type `eventName` for a `target`.

## Arguments
- `eventName`: [EntityEvents](../enums/EntityEvents.md)
Required. A `string` that specifies the in-game event.
- `target`: target
Required. A `string` or [`target selector`](https://learn.microsoft.com/minecraft/creator/documents/commandsintroduction#target-selectors) to identify which entity the event is happening to.
