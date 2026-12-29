---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/ICollectionTreeEntryOptions.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# ICollectionTreeEntryOptions Type Alias

Options to create an entry in a collection tree folder

## Declaration
`export type ICollectionTreeEntryOptions = {
    selected?: boolean;
    image?: ImageResourceData;
    selectable?: boolean;
    removable?: boolean;
    color?: minecraftserver.RGBA;
    userData?: unknown;
    onSelectedChange?: (selected: boolean, folder: ICollectionTreeEntry) => void;
    onBeforeRelocated?: (toFolder: ICollectionTreeFolder, toIndex: number, entry: ICollectionTreeEntry) => boolean;
};`
