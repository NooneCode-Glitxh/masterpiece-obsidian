---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/EntityEventOptions.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# EntityEventOptions Interface

Contains optional parameters for registering an entity event.

## Properties

### **entities**
`entities?: Entity[];`

If this value is set, this event will only fire for entities that match the entities within this collection.

Type: [*Entity*](Entity.md)[]

### **entityTypes**
`entityTypes?: string[];`

If this value is set, this event will only fire if the impacted entities' type matches this parameter.

Type: *string*[]

::: moniker range="=minecraft-bedrock-experimental"
### **excludeNamespaces**
`excludeNamespaces?: string[];`

If this string of arrays has been set, this event will not fire if the impacted entities' namespaces are included in the array. Excluded namespaces takes priority over included Namespaces.

Type: *string*[]

> [!CAUTION]
> This property is still in pre-release.  Its signature may change or it may be removed in future releases.
::: moniker-end

::: moniker range="=minecraft-bedrock-experimental"
### **includeNamespaces**
`includeNamespaces?: string[];`

If this string of arrays has been set, this event will only fire if the impacted entities' namespaces are included in the array. Excluded Namespaces takes priority over included Namespaces.

Type: *string*[]

> [!CAUTION]
> This property is still in pre-release.  Its signature may change or it may be removed in future releases.
::: moniker-end
