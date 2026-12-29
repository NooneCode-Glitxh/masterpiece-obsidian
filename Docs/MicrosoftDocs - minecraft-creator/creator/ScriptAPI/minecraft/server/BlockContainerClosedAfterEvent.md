---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/BlockContainerClosedAfterEvent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# BlockContainerClosedAfterEvent Class

## Extends
- [*BlockEvent*](BlockEvent.md)

Contains information regarding a specific container block being closed.

## Properties

### **closeSource**
`closeSource: ContainerAccessSource;`

The source of the block container being closed.

Type: [*ContainerAccessSource*](ContainerAccessSource.md)

Notes:
  - This property can't be edited in restricted-execution mode.
