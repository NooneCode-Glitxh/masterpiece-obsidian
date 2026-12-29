---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/KeyBindingInfo.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# KeyBindingInfo Type Alias

Additional information about key binding.

## Declaration
`export type KeyBindingInfo = {
    uniqueId: string;
    label?: string;
    tooltip?: string;
    bindingCategory?: string;
    bindingPriority?: number;
};`
