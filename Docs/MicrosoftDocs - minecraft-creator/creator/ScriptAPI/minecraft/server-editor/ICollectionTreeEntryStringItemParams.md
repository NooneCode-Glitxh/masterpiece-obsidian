---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/ICollectionTreeEntryStringItemParams.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# ICollectionTreeEntryStringItemParams Type Alias

Parameters to create string field in a collection tree entry

## Declaration
`export type ICollectionTreeEntryStringItemParams = {
    value: IObservableProp<string>;
    title?: LocalizedString;
    tooltip?: BasicTooltipContent;
    enabled?: boolean;
    visible?: boolean;
    onChange?: (newValue: string, oldValue: string, item: ICollectionTreeEntryStringItem) => void;
};`
