---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/PaneItemStyle.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# PaneItemStyle Type Alias

Optional style arguments for pane items

## Declaration
`export declare type PaneItemStyle = {
    width?: number | LayoutSize | LayoutFlex;
    minWidth?: number | LayoutSize;
    maxWidth?: number | LayoutSize;
    verticalAlignment?: LayoutAlignment;
};`
