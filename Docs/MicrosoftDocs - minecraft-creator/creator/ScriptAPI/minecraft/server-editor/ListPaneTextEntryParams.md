---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/ListPaneTextEntryParams.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# ListPaneTextEntryParams Type Alias

List Pane Text entry creation parameter

## Declaration
`export type ListPaneTextEntryParams = {
    type: ListPaneEntryType.Text;
    value?: IObservableProp<LocalizedString>;
    visible?: boolean;
};`
