---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/CommandsReference/Examples/CommandTypes/type_rawtext.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# Raw JSON Text

A JSON text component for rich formatting. Used for titleraw, tellraw, etc.

**Format:** `{"rawtext":[{"text":"..."}]}`

## Examples

### Values

| Example | Description |
|:--------|:------------|
| `{"rawtext":[{"text":"Hello World"}]}` | Simple raw text |
| `{"rawtext":[{"translate":"commands.op.success","with":["PlayerName"]}]}` | Translated text with parameter |
| `{"rawtext":[{"selector":"@p"}]}` | Display selector result as text |
| `{"rawtext":[{"score":{"name":"@p","objective":"score"}}]}` | Display a scoreboard value |
