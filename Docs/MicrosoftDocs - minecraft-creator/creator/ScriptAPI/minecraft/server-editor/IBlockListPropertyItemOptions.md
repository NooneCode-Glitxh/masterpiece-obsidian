---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/IBlockListPropertyItemOptions.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# IBlockListPropertyItemOptions Interface

## Extends
- *IPropertyItemOptionsBase*

Optional properties for Bool property item

## Properties

### **onChange**
`onChange?: (arg0: ReadonlyArray<string>, arg1: ReadonlyArray<string>) => void;`

This callback is called when UI control value is changed.

Type: (arg0: *ReadonlyArray<string>*, arg1: *ReadonlyArray<string>*) => *void*
