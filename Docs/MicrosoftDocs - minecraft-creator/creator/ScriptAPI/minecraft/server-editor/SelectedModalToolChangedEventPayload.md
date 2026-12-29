---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/SelectedModalToolChangedEventPayload.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# SelectedModalToolChangedEventPayload Type Alias

Modal tool state event payload

## Declaration
`export type SelectedModalToolChangedEventPayload = {
    tool: {
        id: string;
        isActive: boolean;
    } | undefined;
};`
