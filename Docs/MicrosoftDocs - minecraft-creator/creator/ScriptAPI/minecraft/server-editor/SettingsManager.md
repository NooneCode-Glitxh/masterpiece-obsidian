---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/SettingsManager.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# SettingsManager Class

The SettingsManager (accessible from the [*@minecraft/server-editor.ExtensionContext*](../../../scriptapi/minecraft/server-editor/ExtensionContext.md)) is responsible for the management all player settings.

## Properties

### **audio**
`read-only audio: AudioSettings;`

Type: [*AudioSettings*](AudioSettings.md)

### **graphics**
`read-only graphics: GraphicsSettings;`

Manages graphics settings properties.

Type: [*GraphicsSettings*](GraphicsSettings.md)

### **speed**
`read-only speed: SpeedSettings;`

Type: [*SpeedSettings*](SpeedSettings.md)

### **theme**
`read-only theme: ThemeSettings;`

Type: [*ThemeSettings*](ThemeSettings.md)
