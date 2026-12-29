---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/PriorScriptAPI/minecraft/server-1xx/BlockStateArg.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# BlockStateArg Type Alias (Version 1.x.x)

> [!IMPORTANT]
> This documentation is for an older version of this module. Go to the latest documentation [*here*](../../../scriptapi/minecraft/server/BlockStateArg.md).

Type alias used by the [*@minecraft/server.BlockPermutation*](../../../priorscriptapi/minecraft/server-1xx/BlockPermutation.md) matches and resolve functions to narrow block state argument types.

## Declaration
`export type BlockStateArg<T> = T extends `${minecraftvanilladata.MinecraftBlockTypes}` ? T extends keyof minecraftvanilladata.BlockStateMapping ? minecraftvanilladata.BlockStateMapping[T] : never : Record<string, boolean | number | string>;`
