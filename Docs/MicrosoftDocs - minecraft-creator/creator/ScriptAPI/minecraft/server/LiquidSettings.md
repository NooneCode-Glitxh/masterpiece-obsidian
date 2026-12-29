---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/LiquidSettings.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# LiquidSettings Enumeration

Specifies how to handle waterloggable blocks overlapping with existing liquid.

## Constants
### **ApplyWaterlogging**
`ApplyWaterlogging = "ApplyWaterlogging"`

Causes a waterloggable block to become waterlogged, if it overlaps with existing liquid.
### **IgnoreWaterlogging**
`IgnoreWaterlogging = "IgnoreWaterlogging"`

Do not waterlog any waterloggable blocks that overlap existing liquid.
