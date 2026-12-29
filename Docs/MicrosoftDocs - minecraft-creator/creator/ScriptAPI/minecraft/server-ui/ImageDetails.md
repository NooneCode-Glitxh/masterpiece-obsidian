---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-ui/ImageDetails.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# ImageDetails Interface

Details of an image to display.

## Properties

### **imagePackId**
`imagePackId: ObservableString | string;`

Identifier of the resource pack that provides the imageSrc asset.

Type: [*ObservableString*](ObservableString.md) | *string*

### **imageSrc**
`imageSrc: ObservableString | string;`

Path to an image displayed. Loads the image based on the resource pack defined by imagePack.

Type: [*ObservableString*](ObservableString.md) | *string*
