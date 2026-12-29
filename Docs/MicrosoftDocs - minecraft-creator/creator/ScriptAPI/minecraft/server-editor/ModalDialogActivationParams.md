---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/ModalDialogActivationParams.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# ModalDialogActivationParams Type Alias

Parameters required to activate a modal dialog instance

## Declaration
`export type ModalDialogActivationParams<T extends CoreModalDialogType | string> = {
    dialogId: T;
    onResponse?: (payload: (T extends CoreModalDialogType ? ModalDialogCoreResponseType[T] : ModalDialogCustomResponse) | ModalDialogDismissResponse) => void;
} & (T extends CoreModalDialogType ? {
    data: ModalDialogRequestData[T];
} : {
    data?: never;
});`
