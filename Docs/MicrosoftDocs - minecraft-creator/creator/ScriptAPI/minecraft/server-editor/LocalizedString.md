---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/LocalizedString.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# LocalizedString Type Alias

Represents a localized string or an object with a localized string and optional properties

## Declaration
`export declare type LocalizedString = string | {
    id: string;
    props?: string[];
};`
