---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/ItemFilter.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# ItemFilter Interface

Contains options for filtering items.

## Properties

::: moniker range="=minecraft-bedrock-experimental"
### **excludeNamespaces**
`excludeNamespaces?: string[];`

If defined, items with a namespace in `excludeNamespaces` will be rejected by the filter. Excluded namespaces takes priority over included namespaces.

Type: *string*[]

> [!CAUTION]
> This property is still in pre-release.  Its signature may change or it may be removed in future releases.
::: moniker-end

::: moniker range="=minecraft-bedrock-experimental"
### **includeNamespaces**
`includeNamespaces?: string[];`

If defined, items with a namespace in `includeNamespaces` will pass the filter. Excluded namespaces takes priority over included namespaces.

Type: *string*[]

> [!CAUTION]
> This property is still in pre-release.  Its signature may change or it may be removed in future releases.
::: moniker-end

### **includeTypes**
`includeTypes?: (ItemType | string)[];`

If defined, items that match these types are included.

Type: ([*ItemType*](ItemType.md) | *string*)[]
