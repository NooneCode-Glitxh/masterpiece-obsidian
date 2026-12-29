---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/IPlayerLogger.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# IPlayerLogger Interface

Log helper interface for Player.

## Methods
- [debug](#debug)
- [error](#error)
- [info](#info)
- [warning](#warning)

### **debug**
`
debug(message: LocalizedString, props?: IPlayerLoggerProperties): void
`

Dispatch a player log message with Debug log level

#### **Parameters**
- **message**: *LocalizedString*
  
  Message content
- **props**?: *IPlayerLoggerProperties*
  
  Optional player log properties

**Returns** *void*

### **error**
`
error(message: LocalizedString, props?: IPlayerLoggerProperties): void
`

Dispatch a player log message with Error log level

#### **Parameters**
- **message**: *LocalizedString*
  
  Message content
- **props**?: *IPlayerLoggerProperties*
  
  Optional player log properties

**Returns** *void*

### **info**
`
info(message: LocalizedString, props?: IPlayerLoggerProperties): void
`

Dispatch a player log message with Info log level

#### **Parameters**
- **message**: *LocalizedString*
  
  Message content
- **props**?: *IPlayerLoggerProperties*
  
  Optional player log properties

**Returns** *void*

### **warning**
`
warning(message: LocalizedString, props?: IPlayerLoggerProperties): void
`

Dispatch a player log message with Warning log level

#### **Parameters**
- **message**: *LocalizedString*
  
  Message content
- **props**?: *IPlayerLoggerProperties*
  
  Optional player log properties

**Returns** *void*
