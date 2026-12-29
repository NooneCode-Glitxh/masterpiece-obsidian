---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-ui/DropdownItemData.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# DropdownItemData Interface

Represents a single item in a dropdown component.

## Properties

### **description**
`description?: ObservableString | ObservableUIRawMessage | string | UIRawMessage;`

Optional descriptive text shown around the dropdown when this item is selected.

Type: [*ObservableString*](ObservableString.md) | [*ObservableUIRawMessage*](ObservableUIRawMessage.md) | *string* | [*UIRawMessage*](UIRawMessage.md)

### **label**
`label: ObservableString | ObservableUIRawMessage | string | UIRawMessage;`

The text displayed for this item in the dropdown list.

Type: [*ObservableString*](ObservableString.md) | [*ObservableUIRawMessage*](ObservableUIRawMessage.md) | *string* | [*UIRawMessage*](UIRawMessage.md)

### **value**
`value: number;`

The numeric value associated with this dropdown item. This is the value the bound ObservableNumber will be set to when the player selects this item.

Type: *number*
