---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-ui/ModalFormDataToggleOptions.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# ModalFormDataToggleOptions Interface

An interface that is passed into [*@minecraft/server-ui.ModalFormData.toggle*](../../../scriptapi/minecraft/server-ui/ModalFormData.md#toggle) to provide additional options for the toggle creation.

## Properties

### **defaultValue**
`defaultValue?: boolean;`

The default value for the toggle.

Type: *boolean*

### **tooltip**
`tooltip?: minecraftserver.RawMessage | string;`

It will show an exclamation icon that will display a tooltip if it is hovered.

Type: [*@minecraft/server.RawMessage*](../../../scriptapi/minecraft/server/RawMessage.md) | *string*
