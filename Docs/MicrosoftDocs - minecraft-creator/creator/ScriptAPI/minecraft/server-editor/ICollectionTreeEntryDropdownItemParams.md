---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/ICollectionTreeEntryDropdownItemParams.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# ICollectionTreeEntryDropdownItemParams Type Alias

Parameters to create dropdown in a collection tree entry

## Declaration
`export type ICollectionTreeEntryDropdownItemParams = {
    value: IObservableProp<string>;
    title?: LocalizedString;
    tooltip?: BasicTooltipContent;
    enabled?: boolean;
    visible?: boolean;
    menuOptions?: ICollectionTreeEntryDropdownItemMenuOption[];
    onChange?: (newValue: string, oldValue: string, item: ICollectionTreeEntryDropdownItem) => void;
};`
