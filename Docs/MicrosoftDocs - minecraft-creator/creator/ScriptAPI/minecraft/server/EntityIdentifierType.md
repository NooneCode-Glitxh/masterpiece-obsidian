---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/EntityIdentifierType.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# EntityIdentifierType Type Alias

> [!CAUTION]
> This alias is still in pre-release.  Its signature may change or it may be removed in future releases.

## Declaration
`export type EntityIdentifierType<T> = [T] extends [never] ? VanillaEntityIdentifier : T extends string ? VanillaEntityIdentifier | T : never;`
