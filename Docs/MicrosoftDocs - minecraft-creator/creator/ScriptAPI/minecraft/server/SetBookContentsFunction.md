---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/SetBookContentsFunction.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# SetBookContentsFunction Class

## Extends
- [*LootItemFunction*](LootItemFunction.md)

Loot item function that modifies the contents of a dropped book.

## Properties

### **author**
`read-only author: string;`

The name of the book's author.

Type: *string*

### **pages**
`read-only pages: string[];`

An array of text to be placed in the pages of the book.

Type: *string*[]

### **title**
`read-only title: string;`

The book's title.

Type: *string*
