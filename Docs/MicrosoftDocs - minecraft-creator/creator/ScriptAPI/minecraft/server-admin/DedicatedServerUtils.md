---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-admin/DedicatedServerUtils.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# DedicatedServerUtils Class

Contains apis that are only available when in Bedrock Dedicated Server.

## Properties

### **allowList**
`read-only allowList: AllowList;`

Returns an object that manages the server's allow list.

Type: [*AllowList*](AllowList.md)

### **levelStorage**
`read-only levelStorage: LevelStorage;`

Returns an object that manages the level's storage.

Type: [*LevelStorage*](LevelStorage.md)

## Methods
- [reloadCDNConfig](#reloadcdnconfig)
- [reloadPermissions](#reloadpermissions)
- [reloadScriptingConfig](#reloadscriptingconfig)
- [stopServer](#stopserver)

### **reloadCDNConfig**
`
reloadCDNConfig(): void
`

Reloads the cdn configuration from disk.
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can throw errors.
  - Throws [*@minecraft/common.EngineError*](../../../scriptapi/minecraft/common/EngineError.md)

### **reloadPermissions**
`
reloadPermissions(): void
`

Reloads the permissions for the server from disk.
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can throw errors.
  - Throws [*@minecraft/common.EngineError*](../../../scriptapi/minecraft/common/EngineError.md)

### **reloadScriptingConfig**
`
reloadScriptingConfig(): void
`

Reloads the script configuration for the server from disk.
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can throw errors.
  - Throws [*@minecraft/common.EngineError*](../../../scriptapi/minecraft/common/EngineError.md)

### **stopServer**
`
stopServer(): void
`

Shuts down the dedicated server.
  
Notes:
- This function can't be called in restricted-execution mode.
