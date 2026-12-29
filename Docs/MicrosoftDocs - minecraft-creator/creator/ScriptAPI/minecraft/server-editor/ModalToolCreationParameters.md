---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/ModalToolCreationParameters.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# ModalToolCreationParameters Interface

Parameters for creating a modal tool in the tool container

## Properties

### **action**
`action?: RegisteredAction<NoArgsAction>;`

Action associated with tool activation

Type: *RegisteredAction<NoArgsAction>*

### **contentBadgeId**
`contentBadgeId?: string;`

Content badge id associated with the modal tool

Type: *string*

### **icon**
`icon?: string;`

Icon resource

Type: *string*

### **staging**
`staging?: boolean;`

When true, the tool will be excluded from tool groups and tool rail

Type: *boolean*

### **title**
`title?: string;`

Localized title of the tool

Type: *string*

### **tooltip**
`tooltip?: BasicTooltipContent;`

Tooltip description of the tool

Type: *BasicTooltipContent*
