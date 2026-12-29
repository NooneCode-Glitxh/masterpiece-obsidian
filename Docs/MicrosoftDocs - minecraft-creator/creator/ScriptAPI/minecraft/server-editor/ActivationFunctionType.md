---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/ActivationFunctionType.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# ActivationFunctionType Type Alias

Callback type when an extension instance is activated for a given player. It is expected to return an array of disposables that will automatically be cleaned up on shutdown.

## Declaration
`export type ActivationFunctionType<PerPlayerStorageType> = (uiSession: IPlayerUISession<PerPlayerStorageType>) => IDisposable[];`
