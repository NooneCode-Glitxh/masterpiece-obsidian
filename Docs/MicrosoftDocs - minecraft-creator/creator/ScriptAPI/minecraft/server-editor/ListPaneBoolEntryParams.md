---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/ListPaneBoolEntryParams.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# ListPaneBoolEntryParams Type Alias

List Pane Bool entry creation parameter

## Declaration
`export type ListPaneBoolEntryParams = {
    type: ListPaneEntryType.Bool;
    value: IObservableProp<boolean>;
    tooltip?: BasicTooltipContent;
    icon?: string;
    enabled?: boolean;
    visible?: boolean;
    onChange?: (newValue: boolean, oldValue: boolean, entry: IListPaneBoolEntry) => void;
};`
