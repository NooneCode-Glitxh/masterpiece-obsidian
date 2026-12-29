---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/ListPaneEntryMap.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# ListPaneEntryMap Type Alias

List Pane entry type map

## Declaration
`export type ListPaneEntryMap = {
    [ListPaneEntryType.Button]: IListPaneEntry;
    [ListPaneEntryType.Bool]: IListPaneBoolEntry;
    [ListPaneEntryType.Image]: IListPaneImageEntry;
    [ListPaneEntryType.Text]: IListPaneTextEntry;
};`
