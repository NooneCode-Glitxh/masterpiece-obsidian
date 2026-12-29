---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-ui/TextOptions.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# TextOptions Interface

Options for configuring a text component (label or header).

## Properties

### **tooltip**
`tooltip?: ObservableString | ObservableUIRawMessage | string | UIRawMessage;`

Type: [*ObservableString*](ObservableString.md) | [*ObservableUIRawMessage*](ObservableUIRawMessage.md) | *string* | [*UIRawMessage*](UIRawMessage.md)

### **visible**
`visible?: boolean | ObservableBoolean;`

When false or bound to a false ObservableBoolean, the text component is hidden.

Type: *boolean* | [*ObservableBoolean*](ObservableBoolean.md)
