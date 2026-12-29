---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/ModalDialogDataPickerResponse.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# ModalDialogDataPickerResponse Type Alias

Payloads that confirm data picker selection

## Declaration
`export type ModalDialogDataPickerResponse = {
    type: ModalDialogResponseType.Confirm;
    selected: string;
};`
