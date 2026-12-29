---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/PlayerBreakingBlockEventOptions.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# PlayerBreakingBlockEventOptions Interface

An interface that is passed into [*@minecraft/server.PlayerStartBreakingBlockAfterEventSignal.subscribe*](../../../scriptapi/minecraft/server/PlayerStartBreakingBlockAfterEventSignal.md#subscribe) or [*@minecraft/server.PlayerCancelBreakingBlockAfterEventSignal.subscribe*](../../../scriptapi/minecraft/server/PlayerCancelBreakingBlockAfterEventSignal.md#subscribe) that filters out which events are passed to the provided callback.

## Properties

### **blockFilter**
`blockFilter?: BlockFilter;`

The [*@minecraft/server.BlockFilter*](../../../scriptapi/minecraft/server/BlockFilter.md) that the callback should be called for. If undefined, the callback will be called for all blocks.

Type: [*BlockFilter*](BlockFilter.md)

### **playerFilter**
`playerFilter?: EntityFilter;`

The [*@minecraft/server.EntityFilter*](../../../scriptapi/minecraft/server/EntityFilter.md) that the callback should be called for. If undefined, the callback will be called for all players.

Type: [*EntityFilter*](EntityFilter.md)
