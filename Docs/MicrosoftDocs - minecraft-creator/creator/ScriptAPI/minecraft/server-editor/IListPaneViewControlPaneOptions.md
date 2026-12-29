---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/IListPaneViewControlPaneOptions.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# IListPaneViewControlPaneOptions Interface

## Extends
- *IListViewControlPaneOptions*

## Properties

### **filterFlags**
`filterFlags?: ListViewControlFilterFlags;`

Flags to determine visible filters. If undefined it will be All.

Type: *ListViewControlFilterFlags*

### **onFilterChanged**
`onFilterChanged?: (arg0: string[]) => void;`

This function will be called whenever the filter is changed by the user

Type: (arg0: *string*[]) => *void*

### **onShowOptionChanged**
`onShowOptionChanged?: (arg0: number) => void;`

Called when the user selects an entry in the "Show" dropdown. Receives the zero-based option index from the provided showOptions.

Type: (arg0: *number*) => *void*

### **renderInline**
`renderInline?: boolean;`

When true, the view control renders inline at the bottom of the list element instead of in a footer.

Type: *boolean*

### **showOptions**
`showOptions?: {
        label: LocalizedString;
        value: number;
    }[];`

Labels for the "Show" dropdown. When provided, a dropdown is shown and onShowOptionChanged is called with the selected index whenever the user changes the selection.

Type: *{
        label: LocalizedString;
        value: number;
    }*[]

### **sortOptions**
`sortOptions?: ListPaneSortOption[];`

Built-in sort types and custom category IDs, in the order shown by the sort dropdown.

Type: *ListPaneSortOption*[]
