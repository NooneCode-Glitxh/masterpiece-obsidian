---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/BlockContainerOpenedAfterEvent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# BlockContainerOpenedAfterEvent Class

## Extends
- [*BlockEvent*](BlockEvent.md)

Contains information regarding a specific container block being opened.

## Properties

### **openSource**
`openSource: ContainerAccessSource;`

The source of the block container being opened.

Type: [*ContainerAccessSource*](ContainerAccessSource.md)

Notes:
  - This property can't be edited in restricted-execution mode.
