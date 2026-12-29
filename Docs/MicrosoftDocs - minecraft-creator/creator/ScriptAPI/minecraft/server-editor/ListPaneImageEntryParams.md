---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/ListPaneImageEntryParams.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# ListPaneImageEntryParams Type Alias

List Pane Image entry creation parameter

## Declaration
`export type ListPaneImageEntryParams = {
    type: ListPaneEntryType.Image;
    value: IObservableProp<ImageResourceData>;
    visible?: boolean;
};`
