---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/BlockComponentNeighborChangedAfterEvent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# BlockComponentNeighborChangedAfterEvent Class

## Extends
- [*BlockEvent*](BlockEvent.md)

Contains information regarding neighboring block changes for a specific block.

## Methods
- [getChanges](#getchanges)

### **getChanges**
`
getChanges(): NeighborChange[]
`

Returns the neighboring block changes for this event.

**Returns** [*NeighborChange*](NeighborChange.md)[] - One entry for each neighboring direction that changed, ordered by when each direction first changed. If a direction changed multiple times during the tick, the entry contains the permutation before the first change and after the last change. Intermediate permutations are not included.
