---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/WidgetComponentGuideOptions.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# WidgetComponentGuideOptions Interface

## Extends
- [*WidgetComponentBaseOptions*](WidgetComponentBaseOptions.md)

Options for widget guide sensors, including probe directions and which blocks stop the rays.

## Properties

### **blockFilter**
`blockFilter?: WidgetGuideSensorBlockFilter;`

Selects which blocks stop the guide rays. Defaults to WidgetGuideSensorBlockFilter.Any. Boundary walls are unaffected by this option.

Type: [*WidgetGuideSensorBlockFilter*](WidgetGuideSensorBlockFilter.md)

### **directions**
`directions?: WidgetGuideSensorDirection;`

Type: [*WidgetGuideSensorDirection*](WidgetGuideSensorDirection.md)
