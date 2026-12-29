---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/PriorScriptAPI/minecraft/server-1xx/InputInfo.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# InputInfo Class (Version 1.x.x)

> [!IMPORTANT]
> This documentation is for an older version of this module. Go to the latest documentation [*here*](../../../scriptapi/minecraft/server/InputInfo.md).

Contains the input information for a client instance.

## Properties

### **lastInputModeUsed**
`read-only lastInputModeUsed: InputMode;`

The last input mode used by the player.

Type: [*InputMode*](InputMode.md)

Notes:
  - This property can throw errors when used.
    - Throws [*@minecraft/common.EngineError*](../../../scriptapi/minecraft/common/EngineError.md), [*InvalidEntityError*](InvalidEntityError.md)

### **touchOnlyAffectsHotbar**
`read-only touchOnlyAffectsHotbar: boolean;`

Whether the player touch input only affects the touchbar or not.

Type: *boolean*

Notes:
  - This property can throw errors when used.
    - Throws [*InvalidEntityError*](InvalidEntityError.md)

## Methods
- [getButtonState](#getbuttonstate)
- [getMovementVector](#getmovementvector)

### **getButtonState**
`
getButtonState(button: InputButton): ButtonState
`

Retrieves the current state of a button. If a player presses and releases a button really fast this may not ever be set to true. To capture all button state changes, use [*@minecraft/server.PlayerButtonInputAfterEvent*](../../../priorscriptapi/minecraft/server-1xx/PlayerButtonInputAfterEvent.md) via [*@minecraft/server.WorldAfterEvents.playerButtonInput*](../../../priorscriptapi/minecraft/server-1xx/WorldAfterEvents.md#playerbuttoninput)

#### **Parameters**
- **button**: [*InputButton*](InputButton.md)

**Returns** [*ButtonState*](ButtonState.md)
  
Notes:
- This function can throw errors.
  - Throws [*@minecraft/common.EngineError*](../../../scriptapi/minecraft/common/EngineError.md), [*InvalidEntityError*](InvalidEntityError.md)

### **getMovementVector**
`
getMovementVector(): Vector2
`

**Returns** [*Vector2*](Vector2.md)
  
Notes:
- This function can throw errors.
  - Throws [*InvalidEntityError*](InvalidEntityError.md)
