---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/InvalidRecipeError.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# InvalidRecipeError Class

## Extends
- *Error*

Thrown when an invalid recipe identifier is used.

## Properties

### **recipeId**
`read-only recipeId: string;`

The identifier of the invalid recipe.

Type: *string*

Notes:
  - This property can be read in early-execution mode.
