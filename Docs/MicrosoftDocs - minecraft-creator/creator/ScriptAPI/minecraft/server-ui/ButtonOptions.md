---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-ui/ButtonOptions.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# ButtonOptions Interface

Options for configuring a button component.

## Properties

### **disabled**
`disabled?: boolean | ObservableBoolean;`

When true or bound to a true ObservableBoolean, the button is shown but cannot be pressed.

Type: *boolean* | [*ObservableBoolean*](ObservableBoolean.md)

### **imageDetails**
`imageDetails?: ImageDetails;`

Details of an image to display alongside the button label.

Type: [*ImageDetails*](ImageDetails.md)

### **tooltip**
`tooltip?: ObservableString | ObservableUIRawMessage | string | UIRawMessage;`

Text shown in a tooltip when the player hovers over the button.

Type: [*ObservableString*](ObservableString.md) | [*ObservableUIRawMessage*](ObservableUIRawMessage.md) | *string* | [*UIRawMessage*](UIRawMessage.md)

### **visible**
`visible?: boolean | ObservableBoolean;`

When false or bound to a false ObservableBoolean, the button is hidden.

Type: *boolean* | [*ObservableBoolean*](ObservableBoolean.md)
