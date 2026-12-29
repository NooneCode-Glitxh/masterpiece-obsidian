---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/PriorScriptAPI/minecraft/server-ui-1xx/FormResponse.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# FormResponse Class (Version 1.x.x)

> [!IMPORTANT]
> This documentation is for an older version of this module. Go to the latest documentation [*here*](../../../scriptapi/minecraft/server-ui/FormResponse.md).

## Classes that extend FormResponse
- [*ActionFormResponse*](ActionFormResponse.md)
- [*MessageFormResponse*](MessageFormResponse.md)
- [*ModalFormResponse*](ModalFormResponse.md)

Base type for a form response.

## Properties

### **cancelationReason**
`read-only cancelationReason?: FormCancelationReason;`

Contains additional details as to why a form was canceled.

Type: [*FormCancelationReason*](FormCancelationReason.md)

### **canceled**
`read-only canceled: boolean;`

If true, the form was canceled by the player (e.g., they selected the pop-up X close button).

Type: *boolean*
