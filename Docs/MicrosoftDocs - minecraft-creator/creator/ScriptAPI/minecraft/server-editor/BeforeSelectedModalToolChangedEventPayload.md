---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/BeforeSelectedModalToolChangedEventPayload.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# BeforeSelectedModalToolChangedEventPayload Type Alias

Provides an opportunity to cancel a selected-tool change before it is applied. Event handlers may set `cancel` to `true` to prevent the change.

## Declaration
`export type BeforeSelectedModalToolChangedEventPayload = {
    readonly previousToolId: string | undefined;
    readonly nextToolId: string | undefined;
    cancel: boolean;
};`
