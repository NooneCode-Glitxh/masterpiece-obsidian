---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-ui/SliderOptions.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# SliderOptions Interface

Options for configuring a slider component.

## Properties

### **description**
`description?: ObservableString | ObservableUIRawMessage | string | UIRawMessage;`

Descriptive text shown around the slider to provide additional context.

Type: [*ObservableString*](ObservableString.md) | [*ObservableUIRawMessage*](ObservableUIRawMessage.md) | *string* | [*UIRawMessage*](UIRawMessage.md)

### **disabled**
`disabled?: boolean | ObservableBoolean;`

When true or bound to a true ObservableBoolean, the slider is shown but cannot be moved.

Type: *boolean* | [*ObservableBoolean*](ObservableBoolean.md)

::: moniker range="=minecraft-bedrock-experimental"
### **fixedFormatDigits**
`fixedFormatDigits?: number | ObservableNumber;`

If set, displays the number of digits after the decimal point in fixed-point notation. For example, if set to 2, the value 3.14159 will be displayed as 3.14.

Type: *number* | [*ObservableNumber*](ObservableNumber.md)

> [!CAUTION]
> This property is still in pre-release.  Its signature may change or it may be removed in future releases.
::: moniker-end

### **step**
`step?: number | ObservableNumber;`

The increment amount between each slider step. Defaults to 1 if not specified.

Type: *number* | [*ObservableNumber*](ObservableNumber.md)

### **tooltip**
`tooltip?: ObservableString | ObservableUIRawMessage | string | UIRawMessage;`

Text shown in a tooltip when the player hovers over the slider.

Type: [*ObservableString*](ObservableString.md) | [*ObservableUIRawMessage*](ObservableUIRawMessage.md) | *string* | [*UIRawMessage*](UIRawMessage.md)

### **visible**
`visible?: boolean | ObservableBoolean;`

When false or bound to a false ObservableBoolean, the slider is hidden.

Type: *boolean* | [*ObservableBoolean*](ObservableBoolean.md)
