---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/BlockType.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# BlockType Class

The type (or template) of a block. Does not contain permutation data (state) other than the type of block it represents. This type was introduced as of version 1.17.10.21.

## Properties

### **id**
`read-only id: string;`

Block type name - for example, `minecraft:acacia_stairs`.

Type: *string*

### **localizationKey**
`read-only localizationKey: string;`

Key for the localization of this BlockType's name used in .lang files.

Type: *string*
