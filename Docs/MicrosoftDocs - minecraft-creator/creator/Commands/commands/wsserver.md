---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Commands/commands/wsserver.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# `/wsserver` Command
Attempts to connect to the websocket server on the provided URL.

<table>
  <tr>
    <th>Aliases</th>
    <td>/connect</td>
  </tr>
  <tr>
    <th>Permission Level</th>
    <td>Admin</td>
  </tr>
  <tr>
    <th>Requires Cheats?</th>
    <td>Yes</td>
  </tr>
</table>

## Usage
### WSServer
`/wsserver <serverUri: text>`

`Connect` to a given `websocket server URI`.

## Arguments
- `serverUri`: text
A `URI` of the server to connect to. Or use an empty `string`  to disconnect.
