---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/BlockEventOptions.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# BlockEventOptions Interface

Contains optional parameters for registering a block event.

## Properties

### **blockTypes**
`blockTypes?: string[];`

If this value is set, this event will only fire if the impacted block's type matches this parameter.

Type: *string*[]

::: moniker range="=minecraft-bedrock-experimental"
### **excludeNamespaces**
`excludeNamespaces?: string[];`

If this array is set, this event will not fire if the namespace of the impacted block is listed.

Type: *string*[]

> [!CAUTION]
> This property is still in pre-release.  Its signature may change or it may be removed in future releases.
::: moniker-end

::: moniker range="=minecraft-bedrock-experimental"
### **includeNamespaces**
`includeNamespaces?: string[];`

If this array is set, this event will only fire if the namespace of the impacted block is listed.

Type: *string*[]

> [!CAUTION]
> This property is still in pre-release.  Its signature may change or it may be removed in future releases.
::: moniker-end

### **permutations**
`permutations?: BlockPermutation[];`

If this value is set, this event will only fire if the impacted block's permutation matches this parameter.

Type: [*BlockPermutation*](BlockPermutation.md)[]
