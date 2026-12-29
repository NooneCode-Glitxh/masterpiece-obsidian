---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/PackSettingChangeAfterEvent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# PackSettingChangeAfterEvent Class

> [!CAUTION]
> This class is still in pre-release.  Its signature may change or it may be removed in future releases.

Pack setting name and value that changed.

## Properties

### **settingName**
`read-only settingName: string;`

The name of the setting.

Type: *string*

### **settingValue**
`read-only settingValue: string[] | boolean | number | string;`

The value of the setting.

Type: *string*[] | *boolean* | *number* | *string*
