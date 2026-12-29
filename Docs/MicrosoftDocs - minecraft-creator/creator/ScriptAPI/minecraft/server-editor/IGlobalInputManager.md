---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/IGlobalInputManager.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# IGlobalInputManager Interface

## Methods
- [registerBindingCategory](#registerbindingcategory)
- [registerKeyBinding](#registerkeybinding)
- [setMouseIcon](#setmouseicon)

### **registerBindingCategory**
`
registerBindingCategory(id: string, label: string, order: number): void
`

Register a named control category for display in the Control Help panel.

#### **Parameters**
- **id**: *string*
  
  Unique category identifier (use a [*@minecraft/server-editor.CoreInputBindingCategory*](../../../scriptapi/minecraft/server-editor/CoreInputBindingCategory.md) value or a custom string).
- **label**: *string*
  
  Localized display name shown as the group heading.
- **order**: *number*
  
  Numeric sort order; lower values appear first.

**Returns** *void*

### **registerKeyBinding**
`
registerKeyBinding(inputContextId: EditorInputContext, action: SupportedKeyboardActionTypes, binding: KeyBinding, info?: KeyBindingInfo): IRegisteredKeyBinding
`

Register a key press binding for an action which will be handled by the specified input context.

#### **Parameters**
- **inputContextId**: *EditorInputContext*
  
  Id of the UI context to handle this binding.
- **action**: *SupportedKeyboardActionTypes*
  
  Action to register the binding for.
- **binding**: *KeyBinding*
  
  Keyboard binding to invoke action.
- **info**?: *KeyBindingInfo*
  
  Additional information about key binding.

**Returns** *IRegisteredKeyBinding*

### **setMouseIcon**
`
setMouseIcon(contextId: EditorInputContext, mouseIcon: MouseCursorIconType | undefined): void
`

Set or clear the mouse cursor icon for a given editor input context layer.

#### **Parameters**
- **contextId**: *EditorInputContext*
  
  The editor input context id (maps to EditorInputContext).
- **mouseIcon**: *MouseCursorIconType* | *undefined*
  
  The MouseCursorIconType, or null to clear.

**Returns** *void*
