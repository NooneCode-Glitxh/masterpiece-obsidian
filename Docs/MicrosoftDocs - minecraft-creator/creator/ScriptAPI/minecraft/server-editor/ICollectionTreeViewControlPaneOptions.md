---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/ICollectionTreeViewControlPaneOptions.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# ICollectionTreeViewControlPaneOptions Interface

## Extends
- *IListViewControlPaneOptions*

## Properties

### **onFilterChanged**
`onFilterChanged?: (arg0: string[]) => void;`

This function will be called whenever the filter is changed by the user

Type: (arg0: *string*[]) => *void*

### **sortOptions**
`sortOptions?: CollectionTreeSortType[];`

Custom sort options. If undefined, collection tree sort options will be used.

Type: *CollectionTreeSortType*[]
