---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/ListPaneSlotConfiguration.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# ListPaneSlotConfiguration Type Alias

## Declaration
`export declare type ListPaneSlotConfiguration = {
    height: number;
    columns?: number;
    clickable?: boolean;
    outline?: boolean;
    variant?: ListPaneSlotVariant;
    entryLayout: ListPaneSlotLayoutEntry[] | ListPaneSlotLayoutSections;
};`
