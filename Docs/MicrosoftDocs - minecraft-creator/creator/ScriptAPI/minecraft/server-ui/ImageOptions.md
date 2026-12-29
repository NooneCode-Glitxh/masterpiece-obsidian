---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-ui/ImageOptions.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# ImageOptions Interface

Options for configuring an image component.

## Properties

### **onClick**
`onClick?: () => void;`

Sets a callback to be executed when the image is clicked.

Type: () => *void*

### **tooltip**
`tooltip?: ObservableString | ObservableUIRawMessage | string | UIRawMessage;`

Sets a tooltip to be displayed when the user hovers over the image.

Type: [*ObservableString*](ObservableString.md) | [*ObservableUIRawMessage*](ObservableUIRawMessage.md) | *string* | [*UIRawMessage*](UIRawMessage.md)

### **visible**
`visible?: boolean | ObservableBoolean;`

When false or bound to a false ObservableBoolean, the image is hidden.

Type: *boolean* | [*ObservableBoolean*](ObservableBoolean.md)

### **width**
`width?: number | ObservableNumber;`

Sets the width of the image as a percentage of the width of the form. 1 is the entire form width, 0.5 is half of the form width. Greater than 1 or less than/equal to 0 will become 1.

Type: *number* | [*ObservableNumber*](ObservableNumber.md)
