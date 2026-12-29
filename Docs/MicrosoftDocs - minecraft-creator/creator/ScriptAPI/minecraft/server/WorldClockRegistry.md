---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/WorldClockRegistry.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# WorldClockRegistry Class

Provides the functionality for registering custom world clocks. World clocks can only be registered during the system startup event.

## Methods
- [registerClock](#registerclock)

### **registerClock**
`
registerClock(name: string, registrationOptions?: WorldClockRegistrationOptions): void
`

Registers a new custom world clock. Must be called during the system startup event.

#### **Parameters**
- **name**: *string*
  
  The name that represents this world clock. Must have a namespace and use only valid identifier characters. (e.g., 'mypack:my_clock').
- **registrationOptions**?: [*WorldClockRegistrationOptions*](WorldClockRegistrationOptions.md) = `null`
  
  Additional options for registering a world clock, such as including time markers at registration time.
  
Notes:
- This function can be called in early-execution mode.
- This function can throw errors.
  - Throws [*WorldClockInvalidRegistryError*](WorldClockInvalidRegistryError.md), [*WorldClockRegistrationError*](WorldClockRegistrationError.md), [*WorldClockReloadNewWorldClockError*](WorldClockReloadNewWorldClockError.md), [*WorldClockReloadTimeMarkerError*](WorldClockReloadTimeMarkerError.md)
