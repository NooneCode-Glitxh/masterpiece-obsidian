---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/PlayerSwingEventOptions.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# PlayerSwingEventOptions Interface

An interface that is passed into [*@minecraft/server.PlayerSwingStartAfterEventSignal.subscribe*](../../../scriptapi/minecraft/server/PlayerSwingStartAfterEventSignal.md#subscribe) that filters out which events are passed to the provided callback.

## Properties

### **heldItemOption**
`heldItemOption?: HeldItemOption;`

The held item option that the callback should be called for, based on the item in the swinging hand. If undefined, the callback will be called whether or not that hand is holding an item.

Type: [*HeldItemOption*](HeldItemOption.md)

### **swingSource**
`swingSource?: EntitySwingSource;`

The [*@minecraft/server.EntitySwingSource*](../../../scriptapi/minecraft/server/EntitySwingSource.md) that the callback should be called for. If undefined, the callback will be called for all swing sources.

Type: [*EntitySwingSource*](EntitySwingSource.md)
