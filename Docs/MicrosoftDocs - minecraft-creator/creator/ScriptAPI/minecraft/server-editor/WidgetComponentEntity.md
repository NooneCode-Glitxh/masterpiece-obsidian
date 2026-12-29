---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/WidgetComponentEntity.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# WidgetComponentEntity Class

## Extends
- [*WidgetComponentBase*](WidgetComponentBase.md)

## Properties

### **clickable**
`clickable: boolean;`

Type: *boolean*

Notes:
  - This property can't be edited in restricted-execution mode.

## Methods
- [playAnimation](#playanimation)

### **playAnimation**
`
playAnimation(animationName: string): void
`

#### **Parameters**
- **animationName**: *string*
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can throw errors.
  - Throws [*InvalidWidgetComponentError*](InvalidWidgetComponentError.md)
