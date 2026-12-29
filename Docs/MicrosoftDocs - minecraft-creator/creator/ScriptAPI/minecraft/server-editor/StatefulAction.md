---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/StatefulAction.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# StatefulAction Type Alias

An action which returns the activation state.

## Declaration
`export type StatefulAction = {
    readonly actionType: ActionTypes.StatefulAction;
    readonly onExecute: (active: boolean) => void;
};`
