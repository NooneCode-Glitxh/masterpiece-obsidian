---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-ui/ModalFormDataDropdownOptions.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# ModalFormDataDropdownOptions Interface

An interface that is passed into [*@minecraft/server-ui.ModalFormData.dropdown*](../../../scriptapi/minecraft/server-ui/ModalFormData.md#dropdown) to provide additional options for the dropdown creation.

## Properties

### **defaultValueIndex**
`defaultValueIndex?: number;`

The default selected item index. It will be zero in case of not setting this value.

Type: *number*

### **tooltip**
`tooltip?: minecraftserver.RawMessage | string;`

It will show an exclamation icon that will display a tooltip if it is hovered.

Type: [*@minecraft/server.RawMessage*](../../../scriptapi/minecraft/server/RawMessage.md) | *string*
