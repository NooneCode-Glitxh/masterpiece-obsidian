---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-ui/TextFieldOptions.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# TextFieldOptions Interface

Options for configuring a text field component.

## Properties

### **description**
`description?: ObservableString | ObservableUIRawMessage | string | UIRawMessage;`

Descriptive text shown around the text field label to provide additional context.

Type: [*ObservableString*](ObservableString.md) | [*ObservableUIRawMessage*](ObservableUIRawMessage.md) | *string* | [*UIRawMessage*](UIRawMessage.md)

### **disabled**
`disabled?: boolean | ObservableBoolean;`

When true or bound to a true ObservableBoolean, the text field is shown but cannot be edited.

Type: *boolean* | [*ObservableBoolean*](ObservableBoolean.md)

### **tooltip**
`tooltip?: ObservableString | ObservableUIRawMessage | string | UIRawMessage;`

Text shown in a tooltip when the player hovers over the text field.

Type: [*ObservableString*](ObservableString.md) | [*ObservableUIRawMessage*](ObservableUIRawMessage.md) | *string* | [*UIRawMessage*](UIRawMessage.md)

### **visible**
`visible?: boolean | ObservableBoolean;`

When false or bound to a false ObservableBoolean, the text field is hidden.

Type: *boolean* | [*ObservableBoolean*](ObservableBoolean.md)
