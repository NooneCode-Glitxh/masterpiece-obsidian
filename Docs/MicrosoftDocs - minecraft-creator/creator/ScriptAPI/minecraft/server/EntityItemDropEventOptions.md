---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/EntityItemDropEventOptions.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# EntityItemDropEventOptions Interface

An interface that is passed into [*@minecraft/server.EntityItemDropAfterEventSignal.subscribe*](../../../scriptapi/minecraft/server/EntityItemDropAfterEventSignal.md#subscribe) that filters out which events are passed to the provided callback.

## Properties

### **entityFilter**
`entityFilter?: EntityFilter;`

If this value is set, this event will only fire for entities that match.

Type: [*EntityFilter*](EntityFilter.md)

### **itemFilter**
`itemFilter?: ItemFilter;`

If this value is set, this event will only fire if an item in the event matches.

Type: [*ItemFilter*](ItemFilter.md)
