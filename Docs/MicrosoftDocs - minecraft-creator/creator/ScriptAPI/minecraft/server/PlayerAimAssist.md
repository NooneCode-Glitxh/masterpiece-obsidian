---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/PlayerAimAssist.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# PlayerAimAssist Class

A container for APIs related to player aim-assist.

## Properties

### **settings**
`read-only settings?: PlayerAimAssistSettings;`

The player's currently active aim-assist settings, or undefined if not active.

Type: [*PlayerAimAssistSettings*](PlayerAimAssistSettings.md)

## Methods
- [set](#set)

### **set**
`
set(settings?: PlayerAimAssistSettings): void
`

Sets the player's aim-assist settings.

#### **Parameters**
- **settings**?: [*PlayerAimAssistSettings*](PlayerAimAssistSettings.md) = `null`
  
  Aim-assist settings to activate for the player, if undefined aim-assist will be disabled.
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can throw errors.
  - Throws [*@minecraft/common.ArgumentOutOfBoundsError*](../../../scriptapi/minecraft/common/ArgumentOutOfBoundsError.md), [*@minecraft/common.EngineError*](../../../scriptapi/minecraft/common/EngineError.md), *Error*, [*@minecraft/common.InvalidArgumentError*](../../../scriptapi/minecraft/common/InvalidArgumentError.md), [*InvalidEntityError*](InvalidEntityError.md), [*NamespaceNameError*](NamespaceNameError.md)
