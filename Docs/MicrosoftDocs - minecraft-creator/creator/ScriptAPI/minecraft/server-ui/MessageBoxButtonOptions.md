---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-ui/MessageBoxButtonOptions.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# MessageBoxButtonOptions Interface

Options for configuring a message box button.

## Properties

### **imageDetails**
`imageDetails?: ImageDetails;`

Details of an image to display alongside the button label.

Type: [*ImageDetails*](ImageDetails.md)

### **tooltip**
`tooltip?: ObservableString | ObservableUIRawMessage | string | UIRawMessage;`

Text shown in a tooltip when the player hovers over the button.

Type: [*ObservableString*](ObservableString.md) | [*ObservableUIRawMessage*](ObservableUIRawMessage.md) | *string* | [*UIRawMessage*](UIRawMessage.md)
