---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/WidgetGuideSensorBlockFilter.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# WidgetGuideSensorBlockFilter Enumeration

Controls which blocks stop a widget guide sensor. World and widget boundary walls stop the sensor in every mode.

## Constants
### **Any**
`Any = 0`

Uses block selection outlines, including pickable non-colliding blocks such as plants. This is the default and preserves existing guide behavior.
### **Collidable**
`Collidable = 1`

Uses block collision shapes, including partial blocks such as slabs and stairs. Ignores liquids and blocks without collision, such as flowers.
### **FullBlocks**
`FullBlocks = 2`

Uses collision shapes of motion-blocking, cube-shaped blocks only. Ignores liquids, non-colliding blocks, and partial blocks such as slabs and stairs.
