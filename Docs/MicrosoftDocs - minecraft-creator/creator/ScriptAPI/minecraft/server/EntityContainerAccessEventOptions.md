---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/EntityContainerAccessEventOptions.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# EntityContainerAccessEventOptions Interface

Options used to filter entity container access events.

## Properties

### **accessSourceFilter**
`accessSourceFilter?: ContainerAccessSourceFilter;`

If present will filter which container access sources can trigger the event.

Type: [*ContainerAccessSourceFilter*](ContainerAccessSourceFilter.md)

### **entityFilter**
`entityFilter?: EntityFilter;`

If present will filter which entity containers can trigger the event.

Type: [*EntityFilter*](EntityFilter.md)
