---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Commands/commands/aimassist.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# `/aimassist` Command
Enable Aim Assist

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
### `/aimassist <players: target> set [x angle: float] [y angle: float] [max distance: float] [target mode: AimAssistTargetMode] [preset id: string]`

### `/aimassist <players: target> clear`

## Arguments
- `max distance`: float
- `players`: target
- `preset id`: string
- `target mode`: AimAssistTargetMode
- `x angle`: float
- `y angle`: float

## Enums
### `AimAssistTargetMode`

#### Values
- `distance`
- `angle`
