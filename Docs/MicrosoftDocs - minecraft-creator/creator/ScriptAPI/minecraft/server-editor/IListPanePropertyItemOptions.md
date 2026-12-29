---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/IListPanePropertyItemOptions.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# IListPanePropertyItemOptions Interface

## Extends
- *IPropertyItemOptionsBase*

Optional properties for List Pane property item

## Properties

### **categories**
`categories?: Record<string, ListPaneCategory>;`

Categories available to sort or group list pane slots.

Type: *Record<string, ListPaneCategory>*

### **defaultSlots**
`defaultSlots?: ListPaneSlotCreationProps[];`

Default slots to initialize the list with. If undefined, the list will be empty.

Type: *ListPaneSlotCreationProps*[]

### **height**
`height?: number | ListPaneHeight;`

Height behavior for the list. A number is treated as an expand maximum for compatibility.

Type: *number* | *ListPaneHeight*

### **noMargins**
`noMargins?: boolean;`

Removes spacing around clickable list slots.

Type: *boolean*

### **onSlotClicked**
`onSlotClicked?: (arg0: IListPaneSlot) => void;`

This callback is fired whenever a clickable slot is pressed

Type: (arg0: *IListPaneSlot*) => *void*

### **onSlotSelectionChange**
`onSlotSelectionChange?: (arg0: IListPaneSlot, arg1: boolean) => void;`

This callback is fired whenever selected state of a slot is changed

Type: (arg0: *IListPaneSlot*, arg1: *boolean*) => *void*

### **slotConfig**
`slotConfig: ListPaneSlotConfiguration;`

Slot configuration for the list. The slot entry layout must be predefined, and using an incorrect layout while creating slots will throw an error.

Type: *ListPaneSlotConfiguration*

### **title**
`title?: LocalizedString;`

Localized title of the property item.

Type: *LocalizedString*

### **viewFilter**
`viewFilter?: ListPaneViewFilter;`

Filter properties for viewing subset of slots.

Type: *ListPaneViewFilter*

### **viewSortType**
`viewSortType?: ListPaneSortOption;`

Built-in sort type or custom sort category ID to initially select.

Type: *ListPaneSortOption*
