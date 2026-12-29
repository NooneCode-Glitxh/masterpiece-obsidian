---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/ExtensionContextAfterEvents.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# ExtensionContextAfterEvents Class

Contains a set of events that are available across the scope of the ExtensionContext.

## Properties

### **blockPaletteSelectedItemChange**
`read-only blockPaletteSelectedItemChange: BlockPaletteSelectedItemChangeAfterEventSignal;`

Type: [*BlockPaletteSelectedItemChangeAfterEventSignal*](BlockPaletteSelectedItemChangeAfterEventSignal.md)

Notes:
  - This property can be read in early-execution mode.

### **clipboardChange**
`read-only clipboardChange: ClipboardChangeAfterEventSignal;`

Type: [*ClipboardChangeAfterEventSignal*](ClipboardChangeAfterEventSignal.md)

Notes:
  - This property can be read in early-execution mode.

### **currentThemeChange**
`read-only currentThemeChange: CurrentThemeChangeAfterEventSignal;`

Type: [*CurrentThemeChangeAfterEventSignal*](CurrentThemeChangeAfterEventSignal.md)

Notes:
  - This property can be read in early-execution mode.

### **currentThemeColorChange**
`read-only currentThemeColorChange: CurrentThemeColorChangeAfterEventSignal;`

Type: [*CurrentThemeColorChangeAfterEventSignal*](CurrentThemeColorChangeAfterEventSignal.md)

Notes:
  - This property can be read in early-execution mode.

### **cursorPropertyChange**
`read-only cursorPropertyChange: CursorPropertyChangeAfterEventSignal;`

Type: [*CursorPropertyChangeAfterEventSignal*](CursorPropertyChangeAfterEventSignal.md)

Notes:
  - This property can be read in early-execution mode.

### **modeChange**
`read-only modeChange: ModeChangeAfterEventSignal;`

This event triggers when the editor mode changes for the player.

Type: [*ModeChangeAfterEventSignal*](ModeChangeAfterEventSignal.md)

Notes:
  - This property can be read in early-execution mode.

### **SelectionChange**
`read-only SelectionChange: SelectionChangeAfterEventSignal;`

Type: [*SelectionChangeAfterEventSignal*](SelectionChangeAfterEventSignal.md)

Notes:
  - This property can be read in early-execution mode.
