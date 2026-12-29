---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/SoundDefinitionRegistry.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# SoundDefinitionRegistry Class

Provides read-only access to the sound definitions loaded for the current world.

## Methods
- [getDefinitions](#getdefinitions)

### **getDefinitions**
`
getDefinitions(filter?: SoundDefinitionFilter): SoundDefinition[]
`

Returns the sound definitions in the registry, optionally narrowed by a filter.

#### **Parameters**
- **filter**?: [*SoundDefinitionFilter*](SoundDefinitionFilter.md) = `null`
  
  Optional filter applied to each definition. When omitted, every definition is returned.

**Returns** [*SoundDefinition*](SoundDefinition.md)[] - All sound definitions matching the filter, or every sound definition when no filter is supplied.
  
Notes:
- This function can throw errors.
  - Throws [*@minecraft/common.InvalidArgumentError*](../../../scriptapi/minecraft/common/InvalidArgumentError.md)
