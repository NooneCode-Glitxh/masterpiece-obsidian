---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/ICollectionTreeFolderHeaderActionParams.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# ICollectionTreeFolderHeaderActionParams Type Alias

Parameters to create an action button on the folder header

## Declaration
`export type ICollectionTreeFolderHeaderActionParams = {
    title?: LocalizedString;
    tooltip?: BasicTooltipContent;
    enabled?: boolean;
    onClick: (folder: ICollectionTreeFolder) => void;
};`
