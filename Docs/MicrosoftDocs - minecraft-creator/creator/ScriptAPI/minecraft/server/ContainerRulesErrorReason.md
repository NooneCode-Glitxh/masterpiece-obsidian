---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/ContainerRulesErrorReason.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# ContainerRulesErrorReason Enumeration

Reasons that the [*@minecraft/server.ContainerRulesError*](../../../scriptapi/minecraft/server/minecraft-server.md#containerruleserror) was thrown.

## Constants
### **BannedItem**
`BannedItem = "BannedItem"`

Thrown when trying to add item that was defined in [*@minecraft/server.ContainerRules.bannedItems*](../../../scriptapi/minecraft/server/ContainerRules.md#banneditems).
### **NestedStorageItem**
`NestedStorageItem = "NestedStorageItem"`

Thrown when trying to add item with `Storage Item` component to container with [*@minecraft/server.ContainerRules.allowNestedStorageItems*](../../../scriptapi/minecraft/server/ContainerRules.md#allownestedstorageitems) set to false.
### **NotAllowedItem**
`NotAllowedItem = "NotAllowedItem"`

Thrown when trying to add item not defined in non-empty [*@minecraft/server.ContainerRules.allowedItems*](../../../scriptapi/minecraft/server/ContainerRules.md#alloweditems).
### **OverWeightLimit**
`OverWeightLimit = "OverWeightLimit"`

Thrown when trying to add item that pushed the containers weight over the [*@minecraft/server.ContainerRules.weightLimit*](../../../scriptapi/minecraft/server/ContainerRules.md#weightlimit).
### **ZeroWeightItem**
`ZeroWeightItem = "ZeroWeightItem"`

Thrown when trying to add item with zero weight defined by the `Storage Weight Modifier` component to container with a defined [*@minecraft/server.ContainerRules.weightLimit*](../../../scriptapi/minecraft/server/ContainerRules.md#weightlimit)
