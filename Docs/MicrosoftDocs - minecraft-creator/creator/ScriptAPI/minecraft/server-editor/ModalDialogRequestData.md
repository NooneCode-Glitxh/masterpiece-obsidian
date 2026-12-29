---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/ModalDialogRequestData.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# ModalDialogRequestData Type Alias

Data types supported by a modal dialog request

## Declaration
`export type ModalDialogRequestData = {
    [CoreModalDialogType.DataPicker]: {
        default: string;
        variant: DataPickerModalDialogVariant;
    };
};`
