---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/EntityUpgradeAfterEvent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# EntityUpgradeAfterEvent Class

Contains information related to firing of a data driven entity version upgrade.

## Properties

### **entity**
`read-only entity: Entity;`

Entity that the upgrade triggered on.

Type: [*Entity*](Entity.md)

### **upgradeId**
`read-only upgradeId: string;`

Name of the data driven upgrade being triggered.

Type: *string*

## Methods
- [getModifiers](#getmodifiers)

### **getModifiers**
`
getModifiers(): DefinitionModifier[]
`

An updateable list of modifications to component state that are the effect of this triggered upgrade.

**Returns** [*DefinitionModifier*](DefinitionModifier.md)[]
