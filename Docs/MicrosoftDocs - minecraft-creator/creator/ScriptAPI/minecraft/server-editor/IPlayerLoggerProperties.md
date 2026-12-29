---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/IPlayerLoggerProperties.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# IPlayerLoggerProperties Interface

Player Logger Properties.

## Properties

### **alert**
`alert?: boolean;`

Overrides whether this message raises the Editor error state, which flashes the viewport and opens the log panel. When left unset the default applies, which is to raise it for error messages only. Set it to true to raise it for a lower severity message, or false to suppress it for an error.

Type: *boolean*

### **channelMask**
`channelMask?: LogChannel;`

A log channel mask, default is Message

Type: *LogChannel*

### **subMessage**
`subMessage?: LocalizedString;`

A player log sub message for the toast channel

Type: *LocalizedString*
