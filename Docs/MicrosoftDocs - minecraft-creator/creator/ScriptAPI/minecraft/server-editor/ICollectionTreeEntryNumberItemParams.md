---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/ICollectionTreeEntryNumberItemParams.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# ICollectionTreeEntryNumberItemParams Type Alias

Parameters to create number field in a collection tree entry

## Declaration
`export type ICollectionTreeEntryNumberItemParams = {
    value: IObservableProp<number>;
    title?: LocalizedString;
    tooltip?: BasicTooltipContent;
    enabled?: boolean;
    visible?: boolean;
    min?: number;
    max?: number;
    isInteger?: boolean;
    onChange?: (newValue: number, oldValue: number, item: ICollectionTreeEntryNumberItem) => void;
};`
