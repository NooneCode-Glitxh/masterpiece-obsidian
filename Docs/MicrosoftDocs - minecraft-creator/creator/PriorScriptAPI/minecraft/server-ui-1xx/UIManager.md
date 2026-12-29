---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/PriorScriptAPI/minecraft/server-ui-1xx/UIManager.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# UIManager Class (Version 1.x.x)

> [!IMPORTANT]
> This documentation is for an older version of this module. Go to the latest documentation [*here*](../../../scriptapi/minecraft/server-ui/UIManager.md).

## Methods
- [closeAllForms](#closeallforms)

### **closeAllForms**
`
closeAllForms(player: minecraftserver.Player): void
`

#### **Parameters**
- **player**: [*@minecraft/server.Player*](../../../priorscriptapi/minecraft/server-1xx/Player.md)
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can throw errors.
