---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/EntityItemPickupEventOptions.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# EntityItemPickupEventOptions Interface

An interface that is passed into [*@minecraft/server.EntityItemPickupAfterEventSignal.subscribe*](../../../scriptapi/minecraft/server/EntityItemPickupAfterEventSignal.md#subscribe) and [*@minecraft/server.EntityItemPickupBeforeEventSignal.subscribe*](../../../scriptapi/minecraft/server/EntityItemPickupBeforeEventSignal.md#subscribe) that filters out which events are passed to the provided callback.

## Properties

### **entityFilter**
`entityFilter?: EntityFilter;`

If this value is set, this event will only fire for entities that match.

Type: [*EntityFilter*](EntityFilter.md)

### **itemFilter**
`itemFilter?: ItemFilter;`

If this value is set, this event will only fire if an item in the event matches.

Type: [*ItemFilter*](ItemFilter.md)
