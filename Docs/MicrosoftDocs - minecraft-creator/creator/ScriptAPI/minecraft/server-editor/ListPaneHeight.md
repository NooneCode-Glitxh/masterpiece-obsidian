---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/ListPaneHeight.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# ListPaneHeight Type Alias

A supported ListPane height configuration.

## Declaration
`export declare type ListPaneHeight = {
    type: ListPaneHeightType.Fixed;
    height?: number;
} | {
    type: ListPaneHeightType.Fit;
} | {
    type: ListPaneHeightType.Expand;
    maxHeight?: number;
};`
