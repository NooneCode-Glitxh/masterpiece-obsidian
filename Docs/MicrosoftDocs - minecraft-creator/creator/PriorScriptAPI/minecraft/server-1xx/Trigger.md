---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/PriorScriptAPI/minecraft/server-1xx/Trigger.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# Trigger Class (Version 1.x.x)

> [!IMPORTANT]
> This documentation is for an older version of this module. Go to the latest documentation [*here*](../../../scriptapi/minecraft/server/Trigger.md).

Represents a trigger for firing an event.

## Properties

### **eventName**
`eventName: string;`

Event name of the trigger.

Type: *string*

## Methods
- [constructor](#constructor)

### **constructor**
`
new Trigger(eventName: string)
`

Creates a new trigger.

#### **Parameters**
- **eventName**: *string*

**Returns** [*Trigger*](Trigger.md)
