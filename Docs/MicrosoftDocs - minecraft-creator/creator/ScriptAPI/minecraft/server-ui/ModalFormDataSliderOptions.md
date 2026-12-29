---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-ui/ModalFormDataSliderOptions.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# ModalFormDataSliderOptions Interface

An interface that is passed into [*@minecraft/server-ui.ModalFormData.slider*](../../../scriptapi/minecraft/server-ui/ModalFormData.md#slider) to provide additional options for the slider creation.

## Properties

### **defaultValue**
`defaultValue?: number;`

The default value for the slider.

Type: *number*

### **tooltip**
`tooltip?: minecraftserver.RawMessage | string;`

It will show an exclamation icon that will display a tooltip if it is hovered.

Type: [*@minecraft/server.RawMessage*](../../../scriptapi/minecraft/server/RawMessage.md) | *string*

### **valueStep**
`valueStep?: number;`

Defines the increment of values that the slider generates when moved. It will be '1' in case of not providing this.

Type: *number*
