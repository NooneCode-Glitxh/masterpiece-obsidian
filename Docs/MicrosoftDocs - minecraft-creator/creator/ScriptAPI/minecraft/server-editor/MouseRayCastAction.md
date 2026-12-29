---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/MouseRayCastAction.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# MouseRayCastAction Type Alias

An action which returns the ray corresponding to a vector from the users mouse click in the viewport.

## Declaration
`export type MouseRayCastAction = {
    readonly actionType: ActionTypes.MouseRayCastAction;
    readonly onExecute: (mouseRay: Ray, mouseProps: MouseProps) => void;
};`
