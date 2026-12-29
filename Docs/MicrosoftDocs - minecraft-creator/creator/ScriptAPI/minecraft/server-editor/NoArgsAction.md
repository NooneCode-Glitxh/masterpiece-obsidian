---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/NoArgsAction.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# NoArgsAction Type Alias

An action which needs no additional client side arguments on execute

## Declaration
`export type NoArgsAction = {
    readonly actionType: ActionTypes.NoArgsAction;
    readonly onExecute: () => void;
};`
