---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/ListPaneButtonEntryParams.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# ListPaneButtonEntryParams Type Alias

List Pane Button entry creation parameter

## Declaration
`export type ListPaneButtonEntryParams = {
    type: ListPaneEntryType.Button;
    onClick: (entry: IListPaneButtonEntry) => void;
    title?: LocalizedString;
    tooltip?: BasicTooltipContent;
    variant?: ButtonVariant;
    icon?: string;
    enabled?: boolean;
    visible?: boolean;
};`
