---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/ICollectionTreePropertyItemOptions.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# ICollectionTreePropertyItemOptions Interface

## Extends
- *IPropertyItemOptionsBase*

Optional properties for Collection Tree Pane property item

## Properties

### **canDragDropEntries**
`canDragDropEntries?: boolean;`

Setting true will enable drag and drop support for entries.

Type: *boolean*

### **title**
`title?: LocalizedString;`

Localized title of the property item.

Type: *LocalizedString*

### **viewSortType**
`viewSortType?: CollectionTreeSortType;`

Custom sort type for folders view.

Type: *CollectionTreeSortType*
