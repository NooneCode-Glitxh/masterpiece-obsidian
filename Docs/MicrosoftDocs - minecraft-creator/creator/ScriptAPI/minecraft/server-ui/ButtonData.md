---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-ui/ButtonData.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# ButtonData Interface

Data used to configure a button.

## Properties

### **label**
`label: ObservableString | ObservableUIRawMessage | string | UIRawMessage;`

The text label to display on the button.

Type: [*ObservableString*](ObservableString.md) | [*ObservableUIRawMessage*](ObservableUIRawMessage.md) | *string* | [*UIRawMessage*](UIRawMessage.md)

### **onClick**
`onClick: () => void;`

A callback function that is invoked when the player clicks the button.

Type: () => *void*

### **options**
`options?: ButtonOptions;`

Optional configuration for the button, such as a tooltip, disabled state, image, or visibility.

Type: [*ButtonOptions*](ButtonOptions.md)
