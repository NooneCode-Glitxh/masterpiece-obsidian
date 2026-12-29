---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/CommandsReference/Examples/CommandTypes/type_message_root.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# Message

A text message that will be displayed to players. Can include selector mentions that expand to entity names.

**Format:** `Any text, optionally with @selectors`

## Examples

### Values

| Example | Description |
|:--------|:------------|
| `Hello World!` | Simple text message |
| `Welcome, @p!` | Message with nearest player's name |
| `@a has joined the game` | Lists all player names |
