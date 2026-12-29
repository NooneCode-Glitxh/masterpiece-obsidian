---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/ICollectionTreeFolderOptions.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# ICollectionTreeFolderOptions Type Alias

Contains collection folders and entries

## Declaration
`export type ICollectionTreeFolderOptions = {
    uniqueId?: string;
    title?: LocalizedString;
    selected?: boolean;
    expanded?: boolean;
    visible?: boolean;
    removable?: boolean;
    selectable?: boolean;
    userData?: unknown;
    color?: minecraftserver.RGBA;
    action?: ICollectionTreeFolderHeaderActionParams;
    menu?: IMenuCreationParams[];
    onMenuClicked?: (menuId: string, folder: ICollectionTreeFolder) => void;
    onSelectedChange?: (selected: boolean, folder: ICollectionTreeFolder) => void;
    onBeforeRemoved?: (folder: ICollectionTreeFolder) => boolean;
    onBeforeEntryRemoved?: (entry: ICollectionTreeEntry) => boolean;
};`
